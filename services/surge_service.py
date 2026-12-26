"""Persistence and operational constraints for the Surge Book."""

import json
import sqlite3
import uuid
from typing import Any, Dict, Iterable, Optional

from config import DB_PATH, get_logger, utc_now_str
from services.auth_service import require_permission

logger = get_logger(__name__)


def _connect():
    conn = sqlite3.connect(str(DB_PATH), timeout=30)
    conn.row_factory = sqlite3.Row
    return conn


def _now():
    return utc_now_str()


def _decode_state(row):
    state = dict(row)
    state["is_active"] = bool(state["is_active"])
    state["affected_departments"] = json.loads(
        state.pop("affected_departments_json")
    )
    state["capacity_reductions"] = json.loads(
        state.pop("capacity_reductions_json")
    )
    return state


def _read_current(cursor):
    cursor.execute("SELECT * FROM surge_current_state WHERE id = 1")
    row = cursor.fetchone()
    if row is None:
        raise RuntimeError("Surge Book has not been initialized.")
    return _decode_state(row)


def _state_payload(state):
    return {
        "id": 1,
        "is_active": bool(state["is_active"]),
        "surge_type": state["surge_type"],
        "surge_level_pct": int(state["surge_level_pct"]),
        "affected_departments": list(state["affected_departments"]),
        "capacity_reductions": dict(state["capacity_reductions"]),
        "reason": state["reason"],
        "playbook_action": state["playbook_action"],
        "activated_at": state.get("activated_at"),
        "deactivated_at": state.get("deactivated_at"),
        "updated_at": state["updated_at"],
        "updated_by": state["updated_by"],
    }


def _persist_state(cursor, state):
    cursor.execute("""
        UPDATE surge_current_state
        SET is_active = ?, surge_type = ?, surge_level_pct = ?,
            affected_departments_json = ?, capacity_reductions_json = ?,
            reason = ?, playbook_action = ?, activated_at = ?,
            deactivated_at = ?, updated_at = ?, updated_by = ?
        WHERE id = 1
    """, (
        int(state["is_active"]),
        state["surge_type"],
        int(state["surge_level_pct"]),
        json.dumps(state["affected_departments"], sort_keys=True),
        json.dumps(state["capacity_reductions"], sort_keys=True),
        state["reason"],
        state["playbook_action"],
        state.get("activated_at"),
        state.get("deactivated_at"),
        state["updated_at"],
        state["updated_by"],
    ))


def _insert_event(cursor, event_type, previous, current, actor, reason, changes=None):
    event_id = f"SUR-{uuid.uuid4().hex.upper()}"
    occurred_at = _now()
    event = {
        "event_id": event_id,
        "event_type": event_type,
        "previous_state": _state_payload(previous),
        "new_state": _state_payload(current),
        "affected_departments": current["affected_departments"],
        "capacity_changes": changes or {},
        "occurred_at": occurred_at,
        "actor_username": actor,
        "reason": reason,
    }
    cursor.execute("""
        INSERT INTO surge_events (
            event_id, event_type, previous_state_json, new_state_json,
            affected_departments_json, capacity_changes_json, occurred_at,
            actor_username, reason
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        event_id,
        event_type,
        json.dumps(event["previous_state"], sort_keys=True),
        json.dumps(event["new_state"], sort_keys=True),
        json.dumps(event["affected_departments"], sort_keys=True),
        json.dumps(event["capacity_changes"], sort_keys=True),
        occurred_at,
        actor,
        reason,
    ))
    cursor.execute("""
        INSERT INTO sync_outbox (
            event_id, entity_type, entity_id, operation, payload_json,
            status, created_at
        ) VALUES (?, 'surge', ?, 'UPSERT', ?, 'PENDING', ?)
    """, (
        event_id,
        event_id,
        json.dumps({
            "current": _state_payload(current),
            "event": event,
        }, sort_keys=True),
        occurred_at,
    ))
    return event


def _publish_change():
    from services.admission_service import bump_sync_version
    from db.database import sync_pending_outbox

    bump_sync_version("surge", actor="surge-service")
    try:
        sync_pending_outbox()
    except Exception as exc:
        logger.debug("PostgreSQL sync deferred: %s", exc)


def _actor(actor_user):
    return (actor_user or {}).get("username", "system")


def get_active_surge_state():
    conn = _connect()
    try:
        return _read_current(conn.cursor())
    finally:
        conn.close()


def get_surge_book(event_limit=20):
    conn = _connect()
    try:
        cursor = conn.cursor()
        current = _read_current(cursor)
        cursor.execute("""
            SELECT event_id, event_type, previous_state_json, new_state_json,
                   affected_departments_json, capacity_changes_json,
                   occurred_at, actor_username, reason
            FROM surge_events
            ORDER BY occurred_at DESC, rowid DESC
            LIMIT ?
        """, (max(1, min(int(event_limit), 100)),))
        events = []
        for row in cursor.fetchall():
            event = dict(row)
            for source, target in (
                ("previous_state_json", "previous_state"),
                ("new_state_json", "new_state"),
                ("affected_departments_json", "affected_departments"),
                ("capacity_changes_json", "capacity_changes"),
            ):
                event[target] = json.loads(event.pop(source))
            events.append(event)
        return {"current": current, "events": events}
    finally:
        conn.close()


def _validate_configuration(cursor, surge_type, surge_level_pct,
                            affected_departments, capacity_reductions):
    if not surge_type or len(str(surge_type).strip()) > 100:
        raise ValueError("A valid surge type is required.")
    if isinstance(surge_level_pct, bool) or not isinstance(surge_level_pct, int):
        raise ValueError("Surge level must be an integer from 0 to 100.")
    if not 0 <= surge_level_pct <= 100:
        raise ValueError("Surge level must be between 0 and 100 percent.")

    cursor.execute("""
        SELECT department, total_capacity, unavailable_capacity, available_capacity
        FROM department_resources
    """)
    resources = {
        row["department"].strip().lower(): dict(row)
        for row in cursor.fetchall()
    }
    if not resources:
        raise RuntimeError("No department resource data is available.")

    canonical_names = {
        row["department"].strip().lower(): row["department"].strip()
        for row in resources.values()
    }
    affected = set()
    for department in affected_departments:
        key = str(department).strip().lower()
        if key not in canonical_names:
            raise ValueError(f"Unknown affected department '{department}'.")
        affected.add(canonical_names[key])

    reductions = {}
    for department, raw_reduction in capacity_reductions.items():
        key = str(department).strip().lower()
        if key not in canonical_names:
            raise ValueError(f"Unknown capacity department '{department}'.")
        if isinstance(raw_reduction, bool) or not isinstance(raw_reduction, int):
            raise ValueError(f"Capacity reduction for '{department}' must be an integer.")
        resource = resources[key]
        max_reduction = max(0, int(resource["available_capacity"] or 0))
        if raw_reduction < 0 or raw_reduction > max_reduction:
            raise ValueError(
                f"Capacity reduction for '{resource['department']}' must be between 0 "
                f"and its current available capacity ({max_reduction})."
            )
        if raw_reduction:
            reductions[canonical_names[key]] = raw_reduction
            affected.add(canonical_names[key])

    if not affected:
        raise ValueError("Select at least one affected department.")
    if surge_level_pct == 0 and not reductions:
        raise ValueError("Set a non-zero surge level or a capacity reduction.")
    return sorted(affected), reductions


def activate_surge(
    surge_type: str,
    surge_level_pct: int,
    affected_departments: Iterable[str],
    capacity_reductions: Optional[Dict[str, int]] = None,
    reason: str = "",
    playbook_action: str = "",
    actor_user: Optional[Dict[str, Any]] = None,
):
    require_permission("optimization.manage", actor_user)
    if not reason or not reason.strip():
        raise ValueError("A reason for activation is required.")
    actor = _actor(actor_user)
    conn = _connect()
    try:
        conn.execute("BEGIN IMMEDIATE")
        cursor = conn.cursor()
        affected, reductions = _validate_configuration(
            cursor,
            surge_type.strip(),
            surge_level_pct,
            affected_departments,
            capacity_reductions or {},
        )
        previous = _read_current(cursor)
        now = _now()
        current = {
            "is_active": True,
            "surge_type": surge_type.strip(),
            "surge_level_pct": surge_level_pct,
            "affected_departments": affected,
            "capacity_reductions": reductions,
            "reason": reason.strip(),
            "playbook_action": (playbook_action or "").strip(),
            "activated_at": previous.get("activated_at") if previous["is_active"] else now,
            "deactivated_at": None,
            "updated_at": now,
            "updated_by": actor,
        }
        comparable_keys = (
            "is_active", "surge_type", "surge_level_pct", "affected_departments",
            "capacity_reductions", "reason", "playbook_action",
        )
        if previous["is_active"] and all(
            previous[key] == current[key] for key in comparable_keys
        ):
            conn.rollback()
            return {"changed": False, "current": previous}

        _persist_state(cursor, current)
        event_type = "UPDATED" if previous["is_active"] else "ACTIVATED"
        _insert_event(
            cursor, event_type, previous, current, actor, current["reason"],
            {"capacity_reductions": reductions},
        )
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()
    _publish_change()
    return {"changed": True, "current": current}


def deactivate_surge(reason="", actor_user=None):
    require_permission("optimization.manage", actor_user)
    actor = _actor(actor_user)
    conn = _connect()
    try:
        conn.execute("BEGIN IMMEDIATE")
        cursor = conn.cursor()
        previous = _read_current(cursor)
        if not previous["is_active"]:
            conn.rollback()
            return {"changed": False, "current": previous}

        now = _now()
        deactivation_reason = reason.strip() or "Surge deactivated by operator."
        current = {
            **previous,
            "is_active": False,
            "surge_level_pct": 0,
            "affected_departments": [],
            "capacity_reductions": {},
            "reason": deactivation_reason,
            "deactivated_at": now,
            "updated_at": now,
            "updated_by": actor,
        }
        _persist_state(cursor, current)
        _insert_event(
            cursor, "DEACTIVATED", previous, current, actor,
            deactivation_reason, {"capacity_reductions": {}},
        )
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()
    _publish_change()
    return {"changed": True, "current": current}


def record_surge_playbook_action(action, actor_user=None):
    require_permission("optimization.manage", actor_user)
    if not action or not action.strip():
        raise ValueError("A playbook action description is required.")
    actor = _actor(actor_user)
    conn = _connect()
    try:
        conn.execute("BEGIN IMMEDIATE")
        cursor = conn.cursor()
        previous = _read_current(cursor)
        if not previous["is_active"]:
            raise ValueError("Activate a surge before recording a playbook action.")
        current = {
            **previous,
            "playbook_action": action.strip(),
            "updated_at": _now(),
            "updated_by": actor,
        }
        _persist_state(cursor, current)
        _insert_event(
            cursor, "PLAYBOOK_ACTION_RECORDED", previous, current, actor,
            action.strip(),
        )
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()
    _publish_change()
    return {"changed": True, "current": current}


def record_operational_capacity_change(cursor, event_type, actor_user, changes):
    """Append a capacity event in the caller's existing operational transaction."""
    cursor.execute("SELECT * FROM surge_current_state WHERE id = 1")
    row = cursor.fetchone()
    if row is None or not bool(row["is_active"]):
        return False
    previous = _decode_state(row)
    current = {
        **previous,
        "updated_at": _now(),
        "updated_by": _actor(actor_user),
    }
    _persist_state(cursor, current)
    _insert_event(
        cursor, event_type, previous, current, current["updated_by"],
        f"Operational capacity changed: {event_type.lower().replace('_', ' ')}.",
        changes,
    )
    return True


def get_optimizer_operational_context():
    """Return live department capacities and active surge constraints for the optimizer."""
    conn = _connect()
    try:
        cursor = conn.cursor()
        state = _read_current(cursor)
        cursor.execute("""
            SELECT department, available_capacity
            FROM department_resources
        """)
        capacities = {
            row["department"].strip().lower(): max(
                0, int(row["available_capacity"] or 0)
            )
            for row in cursor.fetchall()
        }
    finally:
        conn.close()

    reductions = state["capacity_reductions"] if state["is_active"] else {}

    def effective(department):
        key = department.lower()
        return max(0, capacities.get(key, 0) - int(reductions.get(department, 0)))

    operational_capacities = {
        "Internal Medicine": effective("Medicine"),
        "Emergency": sum(
            effective(name)
            for name in ("ED Adult", "ED Pediatric", "ED Resuscitation")
        ),
        "ICU": sum(effective(name) for name in ("Medical ICU", "Surgical ICU")),
        "Surgery": effective("Surgery"),
        "Pediatrics": effective("Pediatrics"),
    }
    return {
        "surge": state,
        "available_capacities": operational_capacities,
    }


def apply_active_surge_capacity_reductions(capacities):
    """Apply active operational restrictions to a supplied planning-capacity map."""
    context = get_optimizer_operational_context()
    state = context["surge"]
    result = {name: max(0, int(value)) for name, value in capacities.items()}
    if not state["is_active"]:
        return result

    for optimizer_department, current_capacity in context["available_capacities"].items():
        if optimizer_department in result:
            result[optimizer_department] = min(
                result[optimizer_department], current_capacity
            )
    return result


def _overflow_compat_map() -> Dict[str, list]:
    return {
        "Medicine": ["Surgery", "Orthopedics", "Telemetry"],
        "Surgery": ["Medicine", "Orthopedics"],
        "Orthopedics": ["Surgery", "Medicine"],
        "Pediatrics": [],
        "Obstetrics": [],
        "Medical ICU": ["Surgical ICU", "CICU"],
        "Surgical ICU": ["Medical ICU", "CICU"],
        "ED Adult": ["Medicine", "Surgery"],
        "ED Pediatric": ["Pediatrics"],
        "ED Resuscitation": ["Medical ICU", "Surgical ICU"],
    }


def simulate_surge_scenario(
    surge_type: str,
    surge_level_pct: int,
    affected_departments: Iterable[str],
    extra_admissions_by_dept: Optional[Dict[str, int]] = None,
) -> Dict[str, Any]:
    """
    Simulate an emergency admission surge WITHOUT mutating live hospital data.
    Computes current capacity, projected demand, shortages, prioritized operational
    surge playbook steps, and safety-compliant bed reallocation recommendations.
    """
    import math

    level = max(1, min(100, int(surge_level_pct)))
    affected = [str(d).strip() for d in (affected_departments or []) if str(d).strip()]
    if not affected:
        raise ValueError("Select at least one affected department to simulate.")

    conn = _connect()
    try:
        cur = conn.cursor()
        cur.execute("""
            SELECT department, total_capacity, unavailable_capacity, occupied_capacity, available_capacity
            FROM department_resources
            ORDER BY department
        """)
        resources = {r["department"]: dict(r) for r in cur.fetchall()}
    finally:
        conn.close()

    overflow_map = _overflow_compat_map()
    department_impact = []
    reallocations = []
    playbook = []
    spare_by_dept = {d: max(0, int(r["available_capacity"])) for d, r in resources.items()}
    total_shortage = 0
    total_projected = 0
    total_capacity = 0

    for dept in affected:
        res = resources.get(dept)
        if not res:
            continue
        cap = int(res["total_capacity"])
        occ = int(res["occupied_capacity"])
        avail = int(res["available_capacity"])
        base_demand = max(1, occ)
        pct_extra = int(math.ceil(base_demand * (level / 100.0)))
        manual_extra = int((extra_admissions_by_dept or {}).get(dept, 0) or 0)
        extra = max(pct_extra, manual_extra)
        projected_demand = occ + extra
        usable_cap = max(0, cap - int(res["unavailable_capacity"]))
        shortage = max(0, projected_demand - usable_cap)

        total_capacity += usable_cap
        total_projected += projected_demand
        total_shortage += shortage

        department_impact.append({
            "department": dept,
            "current_capacity": usable_cap,
            "occupied": occ,
            "available": avail,
            "surge_added_admissions": extra,
            "projected_demand": projected_demand,
            "shortage": shortage,
        })

        remaining_need = max(0, extra - spare_by_dept.get(dept, 0))
        spare_by_dept[dept] = max(0, spare_by_dept.get(dept, 0) - extra)

        if remaining_need > 0:
            is_icu = "icu" in dept.lower() or "cicu" in dept.lower() or dept == "ED Resuscitation"
            for donor in overflow_map.get(dept, []):
                if donor not in spare_by_dept or donor == dept:
                    continue
                donor_is_icu = "icu" in donor.lower() or "cicu" in donor.lower()
                # Never reallocate general-ward overflow into ICU beds
                if not is_icu and donor_is_icu:
                    continue
                take = min(remaining_need, spare_by_dept[donor])
                if take > 0:
                    spare_by_dept[donor] -= take
                    remaining_need -= take
                    reallocations.append({
                        "priority": 1 if is_icu else 2,
                        "from_department": donor,
                        "to_department": dept,
                        "beds_to_reallocate": int(take),
                        "safety_rule": (
                            "ICU-to-ICU critical-care compatible"
                            if is_icu
                            else "General-ward compatible (ICU protected)"
                        ),
                        "reason": f"Absorb {take} projected surge admission(s) for {dept} using spare capacity in {donor}.",
                    })
                if remaining_need == 0:
                    break
            if remaining_need > 0:
                reallocations.append({
                    "priority": 1,
                    "from_department": "UNALLOCATED (External / Diversion)",
                    "to_department": dept,
                    "beds_to_reallocate": int(remaining_need),
                    "safety_rule": "Capacity infeasible — do not violate safety limits",
                    "reason": f"Infeasible to cover remaining {remaining_need} surge bed(s) internally for {dept}.",
                })

    if total_shortage > 0:
        playbook.append({"priority": "P1", "action": f"Activate {surge_type} (+{level}%) command protocol and notify Bed Control."})
        playbook.append({"priority": "P2", "action": "Prioritize clinical review of ≤6h predicted discharge candidates (manual confirmation only)."})
    else:
        playbook.append({"priority": "P2", "action": f"Place {', '.join(affected)} on heightened surge watch (+{level}%); no internal bed deficit projected."})
    if any(r["from_department"].startswith("UNALLOCATED") for r in reallocations):
        playbook.append({"priority": "P1", "action": "Trigger regional transfer / ambulance diversion review for infeasible surge overflow."})
    if reallocations:
        playbook.append({"priority": "P3", "action": "Approve and execute safety-compliant internal bed reallocations listed above."})
    playbook.append({"priority": "P4", "action": "Expedite EVS cleaning turnover for pending discharge/maintenance beds."})

    suggested_holds = {}
    for item in department_impact:
        if item["shortage"] > 0 and item["available"] > 0:
            suggested_holds[item["department"]] = min(int(item["available"]), max(1, int(item["shortage"])))

    return {
        "simulated_only": True,
        "requires_confirmation": True,
        "surge_type": surge_type,
        "surge_level_pct": level,
        "affected_departments": affected,
        "total_capacity": total_capacity,
        "total_projected_demand": total_projected,
        "total_shortage": total_shortage,
        "department_impact": department_impact,
        "recommended_reallocations": sorted(reallocations, key=lambda r: r["priority"]),
        "playbook": playbook,
        "suggested_capacity_reductions": suggested_holds,
    }


def apply_surge_recommendations(
    simulation_result: Dict[str, Any],
    *,
    confirmed: bool = False,
    reason: str = "",
    actor_user: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """
    Apply a simulated surge scenario to live operational Surge Book state.
    Requires explicit authorized confirmation (confirmed=True + optimization.manage).
    Records the applied action in the audit trail.
    """
    from services.auth_service import log_audit_event

    require_permission("optimization.manage", actor_user)
    if not confirmed:
        raise ValueError("Explicit confirmation is required before applying simulated surge recommendations.")
    if not simulation_result or not simulation_result.get("affected_departments"):
        raise ValueError("A valid surge simulation result is required.")

    surge_type = str(simulation_result.get("surge_type") or "Other")
    surge_level = int(simulation_result.get("surge_level_pct") or 20)
    affected = list(simulation_result["affected_departments"])
    holds = dict(simulation_result.get("suggested_capacity_reductions") or {})
    top_action = (
        simulation_result["playbook"][0]["action"]
        if simulation_result.get("playbook")
        else "Applied simulated surge playbook"
    )
    eff_reason = (reason or f"Confirmed surge simulation ({surge_type} +{surge_level}%)").strip()

    res = activate_surge(
        surge_type=surge_type,
        surge_level_pct=surge_level,
        affected_departments=affected,
        capacity_reductions=holds,
        reason=eff_reason,
        playbook_action=top_action,
        actor_user=actor_user,
    )
    log_audit_event(
        actor_username=_actor(actor_user),
        actor_role=str((actor_user or {}).get("role") or "ADMIN"),
        action="surge.simulation_applied",
        target_id=surge_type,
        target_type="surge_playbook",
        status="SUCCESS",
        details=(
            f"Applied simulated surge ({surge_type} +{surge_level}%) for {', '.join(affected)} "
            f"(shortage={simulation_result.get('total_shortage', 0)}, "
            f"reallocations={len(simulation_result.get('recommended_reallocations', []))})"
        ),
    )
    return res
