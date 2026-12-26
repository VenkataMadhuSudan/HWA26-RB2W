"""Dashboard and operational controls for the persistent Surge Book."""

import pandas as pd
import streamlit as st

from services.admission_service import get_all_departments
from services.auth_service import has_permission
from services.surge_service import (
    activate_surge,
    apply_surge_recommendations,
    deactivate_surge,
    get_surge_book,
    record_surge_playbook_action,
    simulate_surge_scenario,
)


def render_surge_book(compact=True, user=None):
    book = get_surge_book(event_limit=5 if compact else 30)
    state = book["current"]
    st.html("""
    <div class="panel-header" style="margin-bottom: 0.35rem;">
        <div class="panel-title" style="font-size: 0.90rem; white-space: nowrap;">
            <span style="color:#EF4444;">🚨</span> Operational Surge Book
        </div>
    </div>
    """)

    if state["is_active"]:
        st.warning(
            f"**ACTIVE — {state['surge_type']} (+{state['surge_level_pct']}%)**  \n"
            f"Affected: {', '.join(state['affected_departments'])}  \n"
            f"Reason: {state['reason']}"
        )
        if state["capacity_reductions"]:
            st.caption(
                "Surge capacity restrictions: "
                + ", ".join(
                    f"{department}: −{count} beds"
                    for department, count in state["capacity_reductions"].items()
                )
            )
    else:
        st.success("**INACTIVE** — No operational surge is currently active.")

    st.caption(
        f"Last updated: {state['updated_at']} by {state['updated_by']}"
        + (
            f" · Activated: {state['activated_at']}"
            if state["is_active"] and state["activated_at"]
            else ""
        )
    )

    if user is None:
        from services.auth_service import get_current_user
        user = get_current_user()
    can_manage = has_permission(user, "optimization.manage")
    if can_manage:
        _render_controls(state, user)

    if book["events"]:
        st.html("<div style='font-size:0.82rem; font-weight:700; color:#0F172A; margin:0.5rem 0 0.3rem 0;'>Recent Surge Events</div>")
        if compact:
            rows = [{
                "Event": event["event_type"].replace("_", " ").title(),
                "Units": ", ".join(event["affected_departments"]) or "—",
                "By": event["actor_username"],
            } for event in book["events"]]
        else:
            rows = [{
                "Time": event["occurred_at"],
                "Event": event["event_type"].replace("_", " ").title(),
                "Affected Departments": ", ".join(event["affected_departments"]),
                "Responsible User": event["actor_username"],
                "Details": event["reason"],
            } for event in book["events"]]
        st.dataframe(pd.DataFrame(rows), hide_index=True, width="stretch")
    elif not compact:
        st.info("No operational surge events have been recorded.")


def _render_controls(state, user):
    departments = get_all_departments()
    dept_by_name = {
        row["department"]: row for row in departments
        if int(row.get("total_capacity", 0)) > 0
    }
    options = sorted(dept_by_name.keys())

    if not state["is_active"]:
        with st.expander("Activate operational surge", expanded=False):
            affected = st.multiselect(
                "Affected departments",
                options,
                key="surge_activate_departments",
                help="Select departments from the hospital database to configure bed restrictions.",
            )
            with st.form("surge_activate_form"):
                surge_type = st.selectbox(
                    "Surge type",
                    [
                        "Mass Casualty Incident",
                        "Winter Respiratory Surge",
                        "Staffing/Critical Capacity Event",
                        "Other",
                    ],
                    key="surge_activate_type",
                )
                surge_level = st.slider(
                    "Surge demand level (%)",
                    min_value=1,
                    max_value=100,
                    value=20,
                    key="surge_activate_level",
                )
                reductions = {}
                if affected:
                    st.caption("Optional operational bed-capacity restrictions")
                    for department in affected:
                        resource = dept_by_name[department]
                        maximum = max(0, int(resource["available_capacity"]))
                        if maximum:
                            reduction = st.number_input(
                                f"{department} beds unavailable during surge (max {maximum} available)",
                                min_value=0,
                                max_value=maximum,
                                value=min(1, maximum),
                                step=1,
                                key=f"surge_reduction_{department}",
                            )
                            if reduction:
                                reductions[department] = int(reduction)
                        else:
                            st.caption(f"{department}: 0 available beds to restrict.")
                reason = st.text_input(
                    "Reason for activation",
                    key="surge_activate_reason",
                )
                playbook = st.text_input(
                    "Associated playbook / initial action (optional)",
                    key="surge_activate_playbook",
                )
                submitted = st.form_submit_button(
                    "Activate Surge",
                    type="primary",
                    width="stretch",
                )
            if submitted:
                try:
                    result = activate_surge(
                        surge_type=surge_type,
                        surge_level_pct=surge_level,
                        affected_departments=affected,
                        capacity_reductions=reductions,
                        reason=reason,
                        playbook_action=playbook,
                        actor_user=user,
                    )
                    st.success(
                        "Surge activated."
                        if result["changed"]
                        else "This surge configuration is already active."
                    )
                    st.rerun()
                except (ValueError, PermissionError, RuntimeError) as exc:
                    st.error(f"Could not activate surge: {exc}")
    else:
        with st.form("surge_playbook_form"):
            playbook = st.text_input(
                "Record a playbook action",
                key="surge_playbook_action",
            )
            playbook_submitted = st.form_submit_button(
                "Record Playbook Action",
                width="stretch",
            )
        if playbook_submitted:
            try:
                record_surge_playbook_action(playbook, actor_user=user)
                st.success("Playbook action recorded.")
                st.rerun()
            except (ValueError, PermissionError) as exc:
                st.error(f"Could not record playbook action: {exc}")

        with st.form("surge_deactivate_form"):
            reason = st.text_input(
                "Deactivation reason (optional)",
                key="surge_deactivate_reason",
            )
            submitted = st.form_submit_button(
                "Deactivate Surge",
                type="secondary",
                width="stretch",
            )
        if submitted:
            try:
                result = deactivate_surge(reason=reason, actor_user=user)
                st.success(
                    "Surge deactivated."
                    if result["changed"]
                    else "No active surge to deactivate."
                )
                st.rerun()
            except PermissionError as exc:
                st.error(f"Could not deactivate surge: {exc}")

    # Emergency surge simulation & prioritized reallocation playbook (non-mutating until confirmed)
    with st.expander("Simulate surge scenario & reallocation playbook", expanded=False):
        sim_depts = st.multiselect(
            "Departments to stress-test",
            options,
            default=options[:2] if len(options) >= 2 else options,
            key="surge_sim_departments",
        )
        sim_c1, sim_c2 = st.columns(2)
        with sim_c1:
            sim_type = st.selectbox(
                "Scenario type",
                [
                    "Mass Casualty Incident",
                    "Winter Respiratory Surge",
                    "Staffing/Critical Capacity Event",
                    "Other",
                ],
                key="surge_sim_type",
            )
        with sim_c2:
            sim_pct = st.slider(
                "Projected admission surge (%)",
                min_value=5,
                max_value=100,
                value=30,
                key="surge_sim_pct",
            )
        if st.button("Run Surge Simulation", key="surge_sim_run_btn", width="stretch"):
            if not sim_depts:
                st.warning("Select at least one department to simulate.")
            else:
                try:
                    with st.spinner("Computing projected demand & safety-compliant reallocations..."):
                        st.session_state["last_surge_simulation"] = simulate_surge_scenario(
                            surge_type=sim_type,
                            surge_level_pct=sim_pct,
                            affected_departments=sim_depts,
                        )
                except Exception as exc:
                    st.error(f"Simulation failed: {exc}")

        sim_res = st.session_state.get("last_surge_simulation")
        if sim_res:
            k1, k2, k3 = st.columns(3)
            with k1:
                st.metric("Usable Capacity", sim_res["total_capacity"])
            with k2:
                st.metric("Projected Demand", sim_res["total_projected_demand"])
            with k3:
                st.metric("Projected Shortage", sim_res["total_shortage"])

            st.caption("**Department Impact (Simulated — Not Applied)**")
            st.dataframe(pd.DataFrame(sim_res["department_impact"]), hide_index=True, width="stretch")

            if sim_res["recommended_reallocations"]:
                st.caption("**Recommended Bed Reallocations**")
                st.dataframe(pd.DataFrame(sim_res["recommended_reallocations"]), hide_index=True, width="stretch")
            else:
                st.info("No internal bed reallocations required for this scenario.")

            st.caption("**Prioritized Operational Surge Playbook**")
            st.dataframe(pd.DataFrame(sim_res["playbook"]), hide_index=True, width="stretch")

            confirm_apply = st.checkbox(
                "I confirm applying this simulated surge plan to live hospital capacity.",
                value=False,
                key="surge_sim_confirm_chk",
            )
            if st.button(
                "Apply Confirmed Surge Plan",
                key="surge_sim_apply_btn",
                type="primary",
                disabled=not confirm_apply,
                width="stretch",
            ):
                try:
                    apply_surge_recommendations(sim_res, confirmed=True, actor_user=user)
                    st.success("Confirmed surge plan applied and recorded in the audit trail.")
                    st.session_state.pop("last_surge_simulation", None)
                    st.rerun()
                except (ValueError, PermissionError, RuntimeError) as exc:
                    st.error(f"Could not apply surge plan: {exc}")
