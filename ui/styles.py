"""
VitalOptima Custom CSS Stylesheet
Recreates the hospital operations command center aesthetics:
dark navy sidebar, glassmorphic metric cards, responsive grid, and custom widgets.
"""
from ui.styles_sidebar import (
    _SIDEBAR_ICON_PATHS as _SIDEBAR_ICON_PATHS,
    _build_sidebar_icon_css as _build_sidebar_icon_css,
    _svg_data_uri as _svg_data_uri,
    get_sidebar_and_topnav_css as get_sidebar_and_topnav_css,
)


def get_custom_css(theme="Light Mode"):
    is_dark = (theme == "Dark Mode")
    body_bg = "#070F1E" if is_dark else "#F4F8FD"
    panel_bg = "#0D192E" if is_dark else "#FFFFFF"
    border_color = "#1E2D4A" if is_dark else "#CFE0F2"
    text_primary = "#F8FAFC" if is_dark else "#0F223A"
    text_secondary = "#94A3B8" if is_dark else "#64748B"
    card_sub_bg = "#13233D" if is_dark else "#E8F4FD"

    css = """
    <style>
    /* Google Fonts (Latin + Telugu + Devanagari/Hindi Unicode support) */
    @import url('https://fonts.googleapis.com/css2?family=Noto+Sans+Devanagari:wght@400;500;600;700&family=Noto+Sans+Telugu:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    /* VitalOptima Crystal Blue & White Marble Glass Design Tokens */
    :root {
        --vo-primary: #0EA5E9;
        --vo-secondary: #1D6FD8;
        --vo-dark: #0C4A6E;
        --vo-darker: #0B3A5D;
        --vo-light: #E8F4FD;
        --vo-light-hover: #D3EBFC;
        --vo-white: #FFFFFF;
        --vo-bg: #F4F8FD;
        --vo-text: #0F223A;
        --vo-text-muted: #4E6580;
        --vo-border: #CFE0F2;
        --vo-border-strong: #9EC5EA;
        --vo-glass-bg: rgba(255, 255, 255, 0.72);
        --vo-glass-bg-strong: rgba(255, 255, 255, 0.84);
        --vo-glass-border: rgba(255, 255, 255, 0.90);
        --vo-glass-ring: rgba(147, 197, 253, 0.30);
        --vo-glass-blur: blur(18px) saturate(165%);
        --vo-success: #16A34A;
        --vo-warning: #F59E0B;
        --vo-critical: #DC2626;
        --vo-info: #0284C7;
        --vo-radius-sm: 8px;
        --vo-radius-md: 12px;
        --vo-radius-lg: 14px;
        --vo-shadow-sm: 0 2px 10px rgba(12, 58, 104, 0.05), inset 0 1px 0 rgba(255, 255, 255, 0.92);
        --vo-shadow-md: 0 8px 26px rgba(12, 58, 104, 0.08), inset 0 1px 0 rgba(255, 255, 255, 0.95);
        --vo-shadow-lg: 0 16px 38px rgba(12, 58, 104, 0.14), inset 0 1px 0 rgba(255, 255, 255, 0.96);
    }

    /* Global resets & typography — White Marble surface with delicate crystal-blue veining */
    html, body, [class*="css"], .stApp {
        font-family: 'Plus Jakarta Sans', 'Noto Sans Telugu', 'Noto Sans Devanagari', 'Nirmala UI', 'Mangal', 'Gautami', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
        background-color: VAR_BODY_BG !important;
        color: VAR_TEXT_PRIMARY !important;
    }

    .stApp,
    [data-testid="stAppViewContainer"] {
        background:
            radial-gradient(920px 520px at 8% 4%, rgba(186, 230, 253, 0.42), transparent 62%),
            radial-gradient(780px 480px at 94% 12%, rgba(147, 197, 253, 0.30), transparent 60%),
            radial-gradient(860px 560px at 55% 96%, rgba(224, 242, 254, 0.55), transparent 64%),
            linear-gradient(127deg, rgba(255, 255, 255, 0.96) 0%, rgba(240, 247, 254, 0.90) 24%, rgba(226, 238, 250, 0.62) 34%, rgba(255, 255, 255, 0.95) 43%, rgba(235, 244, 252, 0.78) 64%, rgba(214, 231, 247, 0.52) 73%, rgba(252, 253, 255, 0.96) 84%, rgba(238, 246, 254, 0.92) 100%),
            linear-gradient(38deg, rgba(255, 255, 255, 0.85) 0%, rgba(186, 214, 240, 0.16) 46%, rgba(255, 255, 255, 0.90) 52%, rgba(148, 184, 218, 0.14) 76%, rgba(255, 255, 255, 0.94) 100%) !important;
        background-attachment: fixed !important;
    }

    [data-testid="stHeader"] {
        background: rgba(248, 251, 255, 0.55) !important;
        backdrop-filter: blur(12px) saturate(150%) !important;
        -webkit-backdrop-filter: blur(12px) saturate(150%) !important;
    }

    /* Ensure longer Telugu/Hindi button & tab labels wrap cleanly without clipping */
    .stButton > button, button[data-baseweb="tab"] {
        white-space: normal !important;
        word-break: break-word !important;
        line-height: 1.3 !important;
        min-height: 2.3rem;
    }

    /* Global container text */
    [data-testid="stMainBlockContainer"] p,
    [data-testid="stMainBlockContainer"] span,
    [data-testid="stMainBlockContainer"] label,
    [data-testid="stMainBlockContainer"] div,
    [data-testid="stMainBlockContainer"] h1,
    [data-testid="stMainBlockContainer"] h2,
    [data-testid="stMainBlockContainer"] h3,
    [data-testid="stMainBlockContainer"] h4,
    [data-testid="stMainBlockContainer"] h5,
    [data-testid="stMainBlockContainer"] h6,
    [data-testid="stMainBlockContainer"] td,
    [data-testid="stMainBlockContainer"] th,
    [data-testid="stMainBlockContainer"] li {
        color: VAR_TEXT_PRIMARY;
    }
    /* Form controls, inputs, text areas, number inputs, selects */
    input, textarea, select,
    [data-baseweb="input"] input,
    [data-baseweb="textarea"] textarea,
    [data-testid="stTextInput"] input,
    [data-testid="stNumberInput"] input,
    [data-testid="stSelectbox"] div,
    [data-baseweb="select"] div,
    div[role="listbox"],
    div[role="listbox"] div,
    div[role="option"] {
        color: VAR_TEXT_PRIMARY !important;
        -webkit-text-fill-color: VAR_TEXT_PRIMARY !important;
        background-color: VAR_PANEL_BG !important;
        border-color: VAR_BORDER_COLOR !important;
    }

    [data-baseweb="input"]:focus-within,
    [data-baseweb="textarea"]:focus-within,
    [data-baseweb="select"]:focus-within {
        border-color: var(--vo-secondary) !important;
        box-shadow: 0 0 0 3px rgba(14, 165, 233, 0.16) !important;
    }

    div[role="option"]:hover,
    div[role="option"][aria-selected="true"] {
        background-color: var(--vo-light) !important;
        color: var(--vo-dark) !important;
        -webkit-text-fill-color: var(--vo-dark) !important;
    }

    input::placeholder, textarea::placeholder {
        color: VAR_TEXT_SECONDARY !important;
        -webkit-text-fill-color: VAR_TEXT_SECONDARY !important;
    }

    /* Tables & Dataframes */
    [data-testid="stDataFrame"],
    [data-testid="stTable"],
    .stTable,
    table {
        color: var(--vo-text) !important;
        background-color: var(--vo-white) !important;
        border-radius: var(--vo-radius-md);
    }
    [data-testid="stDataFrame"] {
        border: 1px solid var(--vo-border) !important;
        box-shadow: var(--vo-shadow-sm);
    }
    table th {
        color: var(--vo-dark) !important;
        background-color: var(--vo-light) !important;
        border-bottom: 1px solid var(--vo-border-strong) !important;
        font-weight: 700 !important;
    }
    table td {
        color: var(--vo-text) !important;
        border-bottom: 1px solid var(--vo-border) !important;
    }
    table tbody tr:hover td {
        background-color: #EEF6FD !important;
    }

    /* Expanders — Frosted Crystal Glass */
    [data-testid="stExpander"] {
        background: var(--vo-glass-bg) !important;
        backdrop-filter: var(--vo-glass-blur) !important;
        -webkit-backdrop-filter: var(--vo-glass-blur) !important;
        border: 1px solid var(--vo-glass-border) !important;
        border-radius: var(--vo-radius-md) !important;
        box-shadow: var(--vo-shadow-sm), 0 0 0 1px var(--vo-glass-ring) !important;
        overflow: hidden;
    }
    [data-testid="stExpander"] summary:hover {
        background-color: rgba(232, 244, 253, 0.78) !important;
    }

    /* Tabs — Clean Teal Active Indicator */
    [data-baseweb="tab-list"] {
        border-bottom: 1px solid var(--vo-border) !important;
        gap: 0.25rem !important;
    }
    [data-baseweb="tab"] {
        color: var(--vo-text-muted) !important;
        font-weight: 600 !important;
        border-radius: var(--vo-radius-sm) var(--vo-radius-sm) 0 0 !important;
        transition: background-color 0.15s ease, color 0.15s ease;
    }
    [data-baseweb="tab"]:hover {
        background-color: var(--vo-light) !important;
        color: var(--vo-dark) !important;
    }
    [data-baseweb="tab"][aria-selected="true"] {
        color: var(--vo-dark) !important;
        font-weight: 700 !important;
    }
    [data-baseweb="tab-highlight"] {
        background-color: var(--vo-primary) !important;
    }

    .kpi-card-mockup {
        background: var(--vo-glass-bg) !important;
        backdrop-filter: var(--vo-glass-blur) !important;
        -webkit-backdrop-filter: var(--vo-glass-blur) !important;
        border: 1px solid var(--vo-glass-border) !important;
        border-radius: var(--vo-radius-lg) !important;
        box-shadow: var(--vo-shadow-md), 0 0 0 1px var(--vo-glass-ring) !important;
    }

    /* Frosted glass styling for bordered Streamlit containers / panels */
    div[class*="st-key-panel_"],
    [data-testid="stVerticalBlockBorderWrapper"] {
        background: var(--vo-glass-bg) !important;
        backdrop-filter: var(--vo-glass-blur) !important;
        -webkit-backdrop-filter: var(--vo-glass-blur) !important;
        border: 1px solid var(--vo-glass-border) !important;
        border-radius: var(--vo-radius-lg) !important;
        box-shadow: var(--vo-shadow-md), 0 0 0 1px var(--vo-glass-ring) !important;
    }

    /* Sliders — Clean Healthcare Teal Accent */
    [data-testid="stSlider"] div,
    [data-baseweb="slider"] div {
        color: VAR_TEXT_PRIMARY !important;
    }
    div[data-testid="stSlider"] div[role="slider"] {
        background-color: var(--vo-secondary) !important;
        border-color: var(--vo-white) !important;
        box-shadow: 0 0 0 3px rgba(14, 165, 233, 0.26) !important;
    }
    div[data-testid="stSlider"] div[class*="StyledTrack"] > div {
        background-color: var(--vo-primary) !important;
    }
    div[data-testid="stSlider"] div[class*="StyledTrack"] {
        background-color: var(--vo-border) !important;
    }

    /* Captions */
    [data-testid="stCaptionContainer"] p,
    .stCaption {
        color: VAR_TEXT_SECONDARY !important;
    }

    /* Metrics */
    [data-testid="stMetricValue"] div {
        color: VAR_TEXT_PRIMARY !important;
        font-weight: 800 !important;
    }
    [data-testid="stMetricLabel"] p {
        color: VAR_TEXT_SECONDARY !important;
        font-weight: 600 !important;
    }

    /* Main background inherits white marble gradient */
    .stApp {
        max-width: 100% !important;
        overflow-x: clip !important;
    }

    html, body,
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"] {
        max-width: 100% !important;
        overflow-x: clip !important;
    }

    /* Fluid flex/grid children prevent horizontal overflow across all viewports */
    [data-testid="stHorizontalBlock"],
    [data-testid="stColumn"],
    [data-testid="stVerticalBlock"],
    .element-container,
    div[class*="st-key-panel_"] {
        min-width: 0 !important;
        max-width: 100% !important;
    }

    /* Wide tables, charts, and tab strips scroll internally rather than overflowing the page */
    [data-testid="stDataFrame"],
    [data-testid="stTable"],
    [data-testid="stPlotlyChart"],
    .js-plotly-plot {
        max-width: 100% !important;
        overflow-x: auto !important;
    }

    [data-baseweb="tab-list"] {
        overflow-x: auto !important;
        flex-wrap: nowrap !important;
        -webkit-overflow-scrolling: touch;
        scrollbar-width: thin;
        max-width: 100% !important;
    }

    [data-baseweb="tab"] {
        flex-shrink: 0 !important;
        white-space: nowrap !important;
    }

    /* Keep sidebar collapse/expand control comfortably clickable on touch devices */
    [data-testid="stSidebarCollapsedControl"],
    [data-testid="collapsedControl"] {
        min-width: 44px !important;
        min-height: 44px !important;
        z-index: 1000 !important;
    }

    /* Transparent Streamlit Header */
    header[data-testid="stHeader"] {
        background: transparent !important;
    }

    /* Proper compact padding matching command center screenshots */
    .block-container {
        padding-top: 2.35rem !important;
        padding-bottom: 4.5rem !important;
        padding-left: 1.5rem !important;
        padding-right: 1.5rem !important;
        max-width: 100% !important;
    }
    VAR_SIDEBAR_AND_TOPNAV_CSS

    /* Before vs After Optimization styling */
    .before-card {
        background: #F4F8FD;
        border: 1px solid #CFE0F2;
        border-radius: 10px;
        padding: 0.85rem;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
    }

    .after-card {
        background: #E8F4FD;
        border: 1px solid #A7DDE0;
        border-radius: 10px;
        padding: 0.85rem;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
    }

    /* Mockup-Accurate Compact KPI Cards */
    .kpi-card-mockup {
        background: VAR_PANEL_BG !important;
        border-radius: 12px !important;
        padding: 0.95rem 1.1rem !important;
        border: 1px solid VAR_BORDER_COLOR !important;
        box-shadow: var(--vo-shadow-sm) !important;
        display: flex !important;
        flex-direction: column !important;
        justify-content: space-between !important;
        height: 100% !important;
        box-sizing: border-box !important;
    }

    .kpi-mockup-top {
        display: flex;
        align-items: center;
        gap: 0.6rem;
    }

    .kpi-mockup-icon {
        width: 30px;
        height: 30px;
        border-radius: 8px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.05rem;
    }

    .kpi-mockup-title {
        font-weight: 700;
        font-size: 0.88rem;
        color: #0F223A;
    }

    .kpi-mockup-num {
        font-size: 1.55rem;
        font-weight: 800;
        color: #0F223A;
        line-height: 1.1;
        margin-top: 0.4rem;
    }

    .kpi-mockup-denom {
        font-size: 0.95rem;
        font-weight: 600;
        color: #64748B;
    }

    .kpi-mockup-label {
        font-size: 0.72rem;
        color: #64748B;
        font-weight: 500;
        margin-top: 0.1rem;
    }

    .kpi-mockup-progress-row {
        display: flex;
        align-items: center;
        gap: 0.6rem;
        margin-top: 0.5rem;
    }

    .kpi-mockup-track {
        flex: 1;
        height: 6px;
        background: #F1F5F9;
        border-radius: 3px;
        overflow: hidden;
    }

    .kpi-mockup-fill {
        height: 100%;
        border-radius: 3px;
    }

    .kpi-mockup-pct {
        font-size: 0.74rem;
        font-weight: 700;
        color: #475569;
        min-width: 28px;
        text-align: right;
    }

    .kpi-mockup-footer {
        display: flex;
        align-items: center;
        gap: 0.35rem;
        font-size: 0.74rem;
        color: #64748B;
        margin-top: 0.4rem;
        font-weight: 500;
    }

    .kpi-mockup-dot {
        width: 7px;
        height: 7px;
        border-radius: 50%;
        display: inline-block;
    }

    /* Clean Compact Welcome Header */
    .header-mockup {
        margin-bottom: 1.15rem;
    }

    .header-mockup h1 {
        font-size: 1.7rem;
        font-weight: 800;
        color: #0F172A;
        margin: 0 0 0.2rem 0;
        letter-spacing: -0.02em;
    }

    .header-mockup p {
        color: #64748B;
        font-size: 0.88rem;
        margin: 0;
    }

    .opt-tag-before {
        font-size: 0.75rem;
        font-weight: 700;
        color: #475569;
        text-transform: uppercase;
        letter-spacing: 0.04em;
    }

    .opt-tag-after {
        font-size: 0.75rem;
        font-weight: 700;
        color: #10B981;
        text-transform: uppercase;
        letter-spacing: 0.04em;
    }

    .opt-num-large {
        font-size: 1.65rem;
        font-weight: 800;
        color: #0F172A !important;
        margin: 0.2rem 0;
    }

    .opt-subtext {
        font-size: 0.75rem;
        color: #64748B !important;
    }

    .opt-progress-track {
        width: 100%;
        height: 7px;
        background: #CFE0F2;
        border-radius: 4px;
        overflow: hidden;
        margin-top: 0.35rem;
    }

    .opt-progress-fill-blue {
        height: 100%;
        width: 72%;
        background: #1D6FD8;
        border-radius: 4px;
    }

    .opt-progress-fill-green {
        height: 100%;
        width: 86%;
        background: #16A34A;
        border-radius: 4px;
    }

    /* Custom Top Navigation Bar */
    .top-nav-bar {
        display: flex !important;
        flex-direction: row !important;
        justify-content: space-between !important;
        align-items: center !important;
        background: VAR_PANEL_BG !important;
        padding: 0.75rem 1.25rem !important;
        border-radius: 12px !important;
        border: 1px solid VAR_BORDER_COLOR !important;
        margin-bottom: 1.25rem !important;
        box-shadow: 0 1px 3px rgba(0,0,0,0.03) !important;
        width: 100% !important;
    }
    
    .nav-left-group {
        display: flex !important;
        flex-direction: row !important;
        align-items: center !important;
        gap: 1.25rem !important;
    }

    .hospital-badge {
        display: inline-flex !important;
        align-items: center !important;
        gap: 0.5rem !important;
        font-weight: 700 !important;
        color: VAR_TEXT_PRIMARY !important;
        font-size: 0.95rem !important;
        background: VAR_CARD_SUB_BG !important;
        padding: 0.4rem 0.85rem !important;
        border-radius: 8px !important;
        border: 1px solid VAR_BORDER_COLOR !important;
    }

    .nav-time-display {
        font-size: 0.85rem !important;
        color: VAR_TEXT_SECONDARY !important;
        font-weight: 500 !important;
    }

    .nav-right-group {
        display: flex !important;
        flex-direction: row !important;
        align-items: center !important;
        gap: 1rem !important;
    }

    .search-mock {
        background: VAR_CARD_SUB_BG !important;
        border: 1px solid VAR_BORDER_COLOR !important;
        border-radius: 8px !important;
        padding: 0.4rem 1rem !important;
        color: VAR_TEXT_SECONDARY !important;
        font-size: 0.85rem !important;
        display: flex !important;
        align-items: center !important;
        gap: 0.5rem !important;
        width: 320px !important;
    }

    .demo-pill, .live-pill {
        background: rgba(16, 185, 129, 0.12) !important;
        color: #10B981 !important;
        font-size: 0.75rem !important;
        font-weight: 700 !important;
        padding: 0.3rem 0.75rem !important;
        border-radius: 20px !important;
        border: 1px solid rgba(16, 185, 129, 0.3) !important;
        display: inline-flex !important;
        align-items: center !important;
        gap: 0.35rem !important;
    }

    .user-pill {
        display: flex !important;
        align-items: center !important;
        gap: 0.5rem !important;
        font-weight: 600 !important;
        font-size: 0.85rem !important;
        color: VAR_TEXT_PRIMARY !important;
    }

    .user-avatar {
        background: #0C4A6E !important;
        color: white !important;
        border-radius: 50% !important;
        width: 30px !important;
        height: 30px !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        font-weight: 700 !important;
        font-size: 0.8rem !important;
    }

    /* Welcome Header Banner with Hospital Image on Right */
    .welcome-banner {
        background: VAR_PANEL_BG !important;
        border-radius: 14px !important;
        padding: 1.25rem 1.75rem !important;
        border: 1px solid VAR_BORDER_COLOR !important;
        display: flex !important;
        flex-direction: row !important;
        justify-content: space-between !important;
        align-items: center !important;
        margin-bottom: 1.25rem !important;
        box-shadow: 0 1px 4px rgba(0,0,0,0.03) !important;
        position: relative !important;
        overflow: hidden !important;
        width: 100% !important;
    }

    .welcome-content h4 {
        color: #0C4A6E !important;
        font-size: 0.85rem !important;
        font-weight: 700 !important;
        text-transform: uppercase !important;
        letter-spacing: 0.05em !important;
        margin: 0 0 0.25rem 0 !important;
    }

    .welcome-content h1 {
        font-size: 1.85rem !important;
        font-weight: 800 !important;
        color: VAR_TEXT_PRIMARY !important;
        margin: 0 0 0.25rem 0 !important;
        letter-spacing: -0.02em !important;
    }

    .welcome-content p {
        color: VAR_TEXT_SECONDARY !important;
        font-size: 0.92rem !important;
        margin: 0 !important;
    }

    .hospital-image-container {
        width: 340px !important;
        height: 110px !important;
        border-radius: 10px !important;
        overflow: hidden !important;
        border: 1px solid VAR_BORDER_COLOR !important;
        box-shadow: 0 4px 12px rgba(0,0,0,0.1) !important;
        flex-shrink: 0 !important;
    }

    .hospital-image-container img {
        width: 100% !important;
        height: 100% !important;
        object-fit: cover !important;
        display: block !important;
    }

    /* KPI Metric Cards Grid */
    .kpi-card {
        background: #FFFFFF;
        border-radius: 14px;
        padding: 1.25rem;
        border: 1px solid #E2E8F0;
        box-shadow: 0 2px 6px rgba(0,0,0,0.02);
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        height: 100%;
        transition: transform 0.15s ease, box-shadow 0.15s ease;
    }

    .kpi-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 16px rgba(0,0,0,0.04);
    }

    .kpi-header {
        display: flex;
        align-items: center;
        gap: 0.65rem;
        margin-bottom: 0.5rem;
    }

    .kpi-icon-box {
        width: 38px;
        height: 38px;
        border-radius: 8px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.2rem;
    }

    .kpi-title {
        font-weight: 700;
        color: #0F172A;
        font-size: 0.95rem;
    }

    .kpi-subtitle {
        font-size: 0.75rem;
        color: #64748B;
    }

    .kpi-total {
        font-size: 1.5rem;
        font-weight: 800;
        color: #0F172A;
    }

    .kpi-body {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-top: 0.75rem;
        margin-bottom: 0.75rem;
    }

    .kpi-stat-col {
        display: flex;
        flex-direction: column;
        gap: 0.25rem;
    }

    .kpi-stat-item {
        font-size: 0.8rem;
        color: #64748B;
    }

    .stat-val-red {
        font-weight: 800;
        color: #EF4444;
        font-size: 1.25rem;
    }

    .stat-val-green {
        font-weight: 800;
        color: #10B981;
        font-size: 1.25rem;
    }

    .stat-val-dark {
        font-weight: 700;
        color: #1E293B;
        font-size: 0.95rem;
    }

    .kpi-footer-trend {
        font-size: 0.75rem;
        color: #64748B;
        display: flex;
        align-items: center;
        gap: 0.25rem;
        border-top: 1px solid #F1F5F9;
        padding-top: 0.5rem;
        margin-top: auto;
    }

    /* Content Cards (Charts, Tables, Lists) */
    .dashboard-panel {
        background: VAR_PANEL_BG !important;
        border-radius: 12px !important;
        padding: 0.85rem 1rem !important;
        border: 1px solid VAR_BORDER_COLOR !important;
        box-shadow: 0 1px 3px rgba(0,0,0,0.02) !important;
        margin-bottom: 0.65rem !important;
        box-sizing: border-box !important;
    }

    .panel-header {
        display: flex;
        justify-content: space-between;
        align-items: flex-start;
        margin-bottom: 0.5rem;
    }

    .panel-title {
        font-size: 0.95rem;
        font-weight: 700;
        color: #0F172A;
        display: flex;
        align-items: center;
        gap: 0.4rem;
    }

    .panel-subtitle {
        font-size: 0.74rem;
        color: #64748B;
        margin-top: 0.1rem;
    }

    .panel-badge {
        background: #E8F4FD;
        color: #0C4A6E;
        font-size: 0.72rem;
        font-weight: 600;
        padding: 0.2rem 0.5rem;
        border-radius: 5px;
        border: 1px solid #9EC5EA;
    }

    /* Department Status Table */
    .dept-table {
        width: 100%;
        border-collapse: collapse;
        font-size: 0.78rem;
    }

    .dept-table th {
        text-align: left;
        padding: 0.4rem 0.35rem;
        color: #0C4A6E;
        background: #E8F4FD;
        font-weight: 700;
        font-size: 0.72rem;
        border-bottom: 1px solid #CFE0F2;
        white-space: nowrap;
    }

    .dept-table td {
        padding: 0.4rem 0.35rem;
        border-bottom: 1px solid #CFE0F2;
        color: #0F223A;
        font-weight: 500;
        font-size: 0.78rem;
        white-space: nowrap;
    }
    .dept-table tbody tr:hover td {
        background: #EEF6FD;
    }

    .occ-cell {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        white-space: nowrap;
    }

    .occ-bar-pill {
        width: 32px;
        height: 7px;
        border-radius: 4px;
        display: inline-block;
        flex-shrink: 0;
    }

    /* Alerts Drawer */
    .alert-section-title {
        font-size: 0.85rem;
        font-weight: 700;
        color: #0F172A;
        display: flex;
        align-items: center;
        gap: 0.4rem;
        margin-top: 0.5rem;
        margin-bottom: 0.25rem;
    }

    .alert-section-sub {
        font-size: 0.75rem;
        color: #64748B;
        margin-bottom: 0.75rem;
    }

    .alert-item {
        display: flex;
        justify-content: space-between;
        align-items: flex-start;
        padding: 0.6rem 0.25rem;
        border-bottom: 1px solid #F8FAFC;
    }

    .alert-left {
        display: flex;
        gap: 0.65rem;
        align-items: flex-start;
    }

    .alert-dot {
        width: 8px;
        height: 8px;
        border-radius: 50%;
        margin-top: 5px;
        flex-shrink: 0;
    }

    .alert-content {
        display: flex;
        flex-direction: column;
    }

    .alert-heading {
        font-size: 0.82rem;
        font-weight: 700;
        color: #1E293B;
    }

    .alert-desc {
        font-size: 0.75rem;
        color: #64748B;
    }

    .alert-right {
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }

    .alert-time {
        font-size: 0.75rem;
        color: #94A3B8;
    }

    .severity-badge {
        font-size: 0.7rem;
        font-weight: 700;
        padding: 0.15rem 0.45rem;
        border-radius: 4px;
    }

    .badge-high {
        background: #FEE2E2;
        color: #DC2626;
        border: 1px solid #FECACA;
    }

    .badge-medium {
        background: #FEF3C7;
        color: #D97706;
        border: 1px solid #FDE68A;
    }

    .badge-low {
        background: #F0FDF4;
        color: #16A34A;
        border: 1px solid #DCFCE7;
    }

    /* Timeline Widget */
    .timeline-container {
        display: flex;
        flex-direction: column;
        gap: 0.9rem;
        position: relative;
        padding-left: 0.5rem;
    }

    .timeline-item {
        display: flex;
        align-items: flex-start;
        gap: 0.85rem;
        position: relative;
    }

    .timeline-time {
        font-size: 0.8rem;
        font-weight: 700;
        color: #475569;
        min-width: 45px;
    }

    .timeline-bullet {
        width: 10px;
        height: 10px;
        border-radius: 50%;
        margin-top: 4px;
        flex-shrink: 0;
    }

    .timeline-body {
        display: flex;
        flex-direction: column;
    }

    .timeline-title {
        font-size: 0.85rem;
        font-weight: 700;
        color: #0F172A;
    }

    .timeline-detail {
        font-size: 0.78rem;
        color: #64748B;
    }

    /* Quick Action Buttons Grid */
    .quick-actions-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 0.85rem;
    }

    .action-card {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 1rem 0.75rem;
        text-align: center;
        display: flex;
        flex-direction: column;
        align-items: center;
        gap: 0.4rem;
        cursor: pointer;
        transition: all 0.15s ease;
    }

    .action-card:hover {
        border-color: #1D6FD8;
        background: #E8F4FD;
        transform: translateY(-2px);
    }

    .action-icon {
        font-size: 1.5rem;
    }

    .action-label {
        font-size: 0.85rem;
        font-weight: 700;
        color: #1E293B;
    }

    /* Sidebar Logo & Badge */
    .sidebar-brand {
        padding: 0.1rem 0.35rem 0.78rem 0.35rem;
        border-bottom: 1px solid rgba(148, 163, 184, 0.18);
        margin-bottom: 0.68rem;
    }

    .brand-title {
        font-size: 1.3rem;
        font-weight: 800;
        color: #F8FAFC;
        display: flex;
        align-items: center;
        gap: 0.5rem;
        letter-spacing: -0.025em;
    }

    .brand-sub {
        font-size: 0.69rem;
        color: #94A3B8;
        font-weight: 500;
        margin-top: 0.22rem;
        padding-left: 0.05rem;
        white-space: normal;
    }

    .sidebar-demo-card, .sidebar-live-card {
        background: rgba(15, 23, 42, 0.75);
        border: 1px solid #1E293B;
        border-radius: 10px;
        padding: 0.85rem;
        margin-top: 1.5rem;
    }

    .sidebar-demo-title, .sidebar-live-title {
        font-size: 0.75rem;
        font-weight: 700;
        color: #34D399;
        display: flex;
        align-items: center;
        gap: 0.35rem;
        margin-bottom: 0.25rem;
    }

    .sidebar-demo-text, .sidebar-live-text {
        font-size: 0.72rem;
        color: #94A3B8;
        line-height: 1.4;
    }

    /* Footer styling */
    .dashboard-footer {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 1.25rem 0.5rem 0.5rem 0.5rem;
        border-top: 1px solid #E2E8F0;
        margin-top: 1.5rem;
        font-size: 0.8rem;
        color: #64748B;
    }

    .footer-brand {
        display: flex;
        align-items: center;
        gap: 0.5rem;
        font-weight: 600;
    }

    .footer-dot {
        width: 8px;
        height: 8px;
        background: #10B981;
        border-radius: 50%;
        display: inline-block;
    }

    /* Streamlit Button Overrides — Healthcare Teal System */
    div.stButton > button {
        border-radius: 8px !important;
        font-weight: 600 !important;
        transition: all 0.18s ease !important;
    }

    /* Main-content primary action buttons: Dark Teal (#0C4A6E) for WCAG AA 6.07:1 white contrast */
    [data-testid="stMain"] button[kind="primary"]:not(:disabled),
    [data-testid="stMain"] button[kind="primaryFormSubmit"]:not(:disabled),
    [data-testid="stMain"] button[data-testid="stBaseButton-primary"]:not(:disabled),
    [data-testid="stMain"] button[data-testid="stBaseButton-primaryFormSubmit"]:not(:disabled),
    [data-testid="stMain"] button[data-testid="baseButton-primary"]:not(:disabled),
    [data-testid="stMain"] button[data-testid="baseButton-primaryFormSubmit"]:not(:disabled) {
        background-color: var(--vo-dark) !important;
        border: 1px solid var(--vo-dark) !important;
        color: #FFFFFF !important;
        box-shadow: 0 2px 6px rgba(12, 74, 110, 0.18) !important;
    }
    [data-testid="stMain"] button[kind="primary"]:not(:disabled):hover,
    [data-testid="stMain"] button[kind="primaryFormSubmit"]:not(:disabled):hover,
    [data-testid="stMain"] button[data-testid="stBaseButton-primary"]:not(:disabled):hover,
    [data-testid="stMain"] button[data-testid="stBaseButton-primaryFormSubmit"]:not(:disabled):hover,
    [data-testid="stMain"] button[data-testid="baseButton-primary"]:not(:disabled):hover,
    [data-testid="stMain"] button[data-testid="baseButton-primaryFormSubmit"]:not(:disabled):hover {
        background-color: var(--vo-darker) !important;
        border-color: var(--vo-darker) !important;
        box-shadow: 0 4px 12px rgba(0, 87, 94, 0.24) !important;
    }

    /* Main-content secondary action buttons: White surface with Teal border */
    [data-testid="stMain"] button[kind="secondary"]:not(:disabled),
    [data-testid="stMain"] button[data-testid="stBaseButton-secondary"]:not(:disabled),
    [data-testid="stMain"] button[data-testid="baseButton-secondary"]:not(:disabled) {
        background-color: #FFFFFF !important;
        border: 1px solid var(--vo-secondary) !important;
        color: var(--vo-dark) !important;
    }
    [data-testid="stMain"] button[kind="secondary"]:not(:disabled) p,
    [data-testid="stMain"] button[data-testid="stBaseButton-secondary"]:not(:disabled) p,
    [data-testid="stMain"] button[data-testid="baseButton-secondary"]:not(:disabled) p {
        color: var(--vo-dark) !important;
    }
    [data-testid="stMain"] button[kind="secondary"]:not(:disabled):hover,
    [data-testid="stMain"] button[data-testid="stBaseButton-secondary"]:not(:disabled):hover,
    [data-testid="stMain"] button[data-testid="baseButton-secondary"]:not(:disabled):hover {
        background-color: var(--vo-light) !important;
        border-color: var(--vo-dark) !important;
    }

    /* Disabled button clarity */
    button:disabled,
    button[disabled] {
        background-color: #F1F5F9 !important;
        border-color: #CFE0F2 !important;
        color: #94A3B8 !important;
        -webkit-text-fill-color: #94A3B8 !important;
        cursor: not-allowed !important;
        box-shadow: none !important;
        opacity: 0.78 !important;
    }

    /* Enforce crisp white typography inside primary action buttons */
    button[kind="primary"]:not(:disabled),
    button[kind="primaryFormSubmit"]:not(:disabled),
    button[data-testid="stBaseButton-primary"]:not(:disabled),
    button[data-testid="stBaseButton-primaryFormSubmit"]:not(:disabled),
    button[data-testid="baseButton-primary"]:not(:disabled),
    button[data-testid="baseButton-primaryFormSubmit"]:not(:disabled),
    button[kind="primary"]:not(:disabled) *,
    button[kind="primaryFormSubmit"]:not(:disabled) *,
    button[data-testid="stBaseButton-primary"]:not(:disabled) *,
    button[data-testid="stBaseButton-primaryFormSubmit"]:not(:disabled) *,
    button[data-testid="baseButton-primary"]:not(:disabled) *,
    button[data-testid="baseButton-primaryFormSubmit"]:not(:disabled) * {
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
    }

    /* Tightly adjacent container panels with dynamic responsive sizing */
    div[class*="st-key-panel_"]:not([class*="st-key-panel_ai_summary_drawer"]) {
        background: VAR_PANEL_BG !important;
        border-radius: 12px !important;
        padding: 0.85rem 1.0rem !important;
        border: 1px solid VAR_BORDER_COLOR !important;
        box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04) !important;
        box-sizing: border-box !important;
        margin-bottom: 0 !important;
        width: 100% !important;
    }
    [data-testid="stColumn"] [data-testid="stVerticalBlock"] {
        gap: 0.5rem !important;
    }
    [data-testid="stHorizontalBlock"] {
        gap: 0.5rem !important;
    }
    div[class*="st-key-panel_"]:not([class*="st-key-panel_ai_summary_drawer"]) > div {
        background: transparent !important;
        border: none !important;
        box-shadow: none !important;
        padding: 0 !important;
    }

    /* Global Keyboard Accessibility: High-contrast visible focus indicators */
    button:focus-visible,
    a:focus-visible,
    input:focus-visible,
    select:focus-visible,
    textarea:focus-visible,
    [role="button"]:focus-visible,
    [role="tab"]:focus-visible,
    [tabindex]:focus-visible {
        outline: 3px solid #1E60F2 !important;
        outline-offset: 2px !important;
        box-shadow: 0 0 0 4px rgba(30, 96, 242, 0.25) !important;
    }

    [data-testid="stSidebar"] button:focus-visible,
    [data-testid="stSidebar"] a:focus-visible,
    [data-testid="stSidebar"] [tabindex]:focus-visible {
        outline: 3px solid #93C5FD !important;
        outline-offset: 2px !important;
        box-shadow: 0 0 0 4px rgba(147, 197, 253, 0.35) !important;
    }

    @media (prefers-reduced-motion: reduce) {
        *, *::before, *::after {
            animation-duration: 0.01ms !important;
            animation-iteration-count: 1 !important;
            transition-duration: 0.01ms !important;
            scroll-behavior: auto !important;
        }
    }

    /* Responsive Design System across Desktop, Laptop, Tablet, Mobile */
    @media (max-width: 1280px) {
        .block-container {
            padding-left: 1.0rem !important;
            padding-right: 1.0rem !important;
        }
        .kpi-card-mockup {
            padding: 0.75rem 0.85rem !important;
        }
        .kpi-mockup-num {
            font-size: 1.35rem !important;
        }
    }

    @media (max-width: 1100px) {
        [data-testid="stHorizontalBlock"] {
            flex-wrap: wrap !important;
        }
        [data-testid="stHorizontalBlock"] > [data-testid="stColumn"] {
            flex: 1 1 100% !important;
            min-width: 100% !important;
        }
    }

    @media (max-width: 1024px) {
        .welcome-header-img {
            width: 160px !important;
            height: 58px !important;
        }
        .top-nav-search {
            width: 180px !important;
            font-size: 0.75rem !important;
        }
    }

    @media (max-width: 860px) {
        .welcome-header-img {
            display: none !important;
        }
        .top-nav-search {
            display: none !important;
        }
    }

    @media (max-width: 768px) {
        .block-container {
            padding-top: 2.75rem !important;
            padding-left: 0.65rem !important;
            padding-right: 0.65rem !important;
            padding-bottom: 5rem !important;
        }
        .top-nav-container,
        div[class*="st-key-top_nav_bar"] > div {
            flex-direction: column !important;
            gap: 0.5rem !important;
            align-items: stretch !important;
        }
        div[class*="st-key-top_nav_bar"] div {
            flex-wrap: wrap !important;
            max-width: 100% !important;
        }
        .welcome-header-container {
            flex-direction: column !important;
            padding: 0.75rem 0.95rem !important;
        }
        .kpi-card-mockup {
            margin-bottom: 0.5rem !important;
            min-height: auto !important;
        }
        .dashboard-footer {
            flex-direction: column !important;
            gap: 0.5rem !important;
            text-align: center !important;
            padding-right: 1rem !important;
            padding-bottom: 4.5rem !important;
        }
        /* Comfortable touch targets (>= 44px) for buttons, tabs, and inputs on mobile/tablet */
        .stButton > button,
        [data-baseweb="tab"],
        [data-baseweb="select"] > div,
        [data-testid="stDateInput"] input,
        [data-testid="stTextInput"] input,
        [data-testid="stNumberInput"] input,
        [data-testid="stSidebar"] div[class*="st-key-sidebar_nav_menu"] button,
        [data-testid="stSidebar"] div[class*="st-key-btn_sidebar_settings"] button {
            min-height: 44px !important;
        }
        [data-testid="stForm"],
        [data-testid="stDateInput"],
        [data-testid="stMultiSelect"],
        [data-testid="stTextInput"],
        [data-testid="stNumberInput"],
        [data-testid="stSelectbox"] {
            width: 100% !important;
            max-width: 100% !important;
            min-width: 0 !important;
        }
        [data-testid="stMetric"] {
            min-width: 0 !important;
            max-width: 100% !important;
            overflow-wrap: anywhere !important;
        }
        [data-testid="stMetricValue"] {
            font-size: clamp(1.15rem, 4.5vw, 1.65rem) !important;
            white-space: normal !important;
        }
        [data-testid="stDataFrame"],
        [data-testid="stTable"] {
            width: 100% !important;
            max-width: 100% !important;
            overflow-x: auto !important;
            -webkit-overflow-scrolling: touch;
        }
        [data-testid="stSidebar"] {
            max-width: 85vw !important;
        }
        [data-testid="stSidebar"] div[class*="st-key-sidebar_nav_menu"] button p {
            white-space: normal !important;
            line-height: 1.25 !important;
        }
        [data-testid="stDialog"] > div,
        [role="dialog"] {
            max-width: calc(100vw - 16px) !important;
            width: calc(100vw - 16px) !important;
            max-height: 90vh !important;
            overflow-y: auto !important;
            margin: 8px auto !important;
        }
        [data-baseweb="popover"] {
            max-width: calc(100vw - 16px) !important;
        }
        h1 { font-size: clamp(1.3rem, 5vw, 1.75rem) !important; overflow-wrap: anywhere !important; }
        h2 { font-size: clamp(1.15rem, 4.4vw, 1.5rem) !important; overflow-wrap: anywhere !important; }
        h3 { font-size: clamp(1.0rem, 3.8vw, 1.25rem) !important; overflow-wrap: anywhere !important; }
    }

    @media (max-width: 480px) {
        .block-container {
            padding-top: 2.6rem !important;
            padding-left: 0.45rem !important;
            padding-right: 0.45rem !important;
            padding-bottom: 5.25rem !important;
        }
        .kpi-card-mockup {
            padding: 0.65rem 0.75rem !important;
        }
        .kpi-mockup-num {
            font-size: 1.2rem !important;
        }
        div[class*="st-key-panel_"]:not([class*="st-key-panel_ai_summary_drawer"]) {
            padding: 0.65rem 0.7rem !important;
            border-radius: 10px !important;
        }
        div[class*="st-key-btn_floating_ai_trigger"] button,
        div[data-testid*="btn_floating_ai_trigger"] button {
            bottom: 14px !important;
            right: 14px !important;
            width: 48px !important;
            height: 48px !important;
            min-height: 48px !important;
            font-size: 1.2rem !important;
        }
    }
    /* Floating AI Assistant Trigger & Insights Drawer */
    div[class*="st-key-btn_floating_ai_trigger"] button,
    div[data-testid*="btn_floating_ai_trigger"] button {
        position: fixed !important;
        bottom: 24px !important;
        right: 24px !important;
        width: 58px !important;
        height: 58px !important;
        min-height: 58px !important;
        border-radius: 50% !important;
        background: linear-gradient(135deg, #1D6FD8 0%, #0C4A6E 100%) !important;
        color: #FFFFFF !important;
        border: 2px solid rgba(255, 255, 255, 0.5) !important;
        box-shadow: 0 10px 25px -4px rgba(12, 74, 110, 0.45), 0 6px 12px -2px rgba(12, 58, 104, 0.22) !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        font-size: 1.45rem !important;
        cursor: pointer !important;
        z-index: 9990 !important;
        transition: all 0.25s cubic-bezier(0.4, 0, 0.2, 1) !important;
    }
    div[class*="st-key-btn_floating_ai_trigger"] button *,
    div[data-testid*="btn_floating_ai_trigger"] button * {
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
    }
    div[class*="st-key-btn_floating_ai_trigger"] button:hover {
        transform: scale(1.08) translateY(-2px) !important;
        box-shadow: 0 14px 28px -4px rgba(12, 74, 110, 0.55) !important;
    }
    div[class*="st-key-panel_ai_summary_drawer"] {
        position: fixed !important;
        bottom: 92px !important;
        right: 24px !important;
        width: 430px !important;
        max-width: calc(100vw - 36px) !important;
        max-height: 78vh !important;
        background: #FFFFFF !important;
        border: 1px solid #CFE0F2 !important;
        border-radius: 12px !important;
        box-shadow: 0 20px 44px -12px rgba(12, 58, 104, 0.24) !important;
        z-index: 9991 !important;
        overflow-y: auto !important;
        padding: 0.95rem 1rem !important;
    }

    /* =========================================================================
       Dashboard Component Panels & Interactive Action Cards
       ========================================================================= */
    div[class*="st-key-panel_active_alerts"],
    div[class*="st-key-panel_ai_recommendation"],
    div[class*="st-key-panel_whatif_simulator"] {
        margin-bottom: 0 !important;
    }

    div[class*="st-key-qa_"] button {
        font-size: 0.78rem !important;
        padding: 0.42rem 0.5rem !important;
        white-space: nowrap !important;
        min-height: 36px !important;
    }

    div[class*="st-key-btn_view_all_alerts_link"] button,
    div[data-testid*="btn_view_all_alerts_link"] button,
    div[class*="st-key-btn_view_rec_details_link"] button,
    div[data-testid*="btn_view_rec_details_link"] button,
    div[class*="st-key-btn_run_sim_trigger_link"] button,
    div[data-testid*="btn_run_sim_trigger_link"] button {
        background: transparent !important;
        border: none !important;
        color: #0C4A6E !important;
        font-size: 0.74rem !important;
        font-weight: 600 !important;
        padding: 0 !important;
        margin: 0 !important;
        box-shadow: none !important;
        height: auto !important;
        min-height: auto !important;
        text-align: right !important;
        float: right !important;
        white-space: nowrap !important;
    }

    div[class*="st-key-btn_view_all_alerts_link"] button:hover,
    div[data-testid*="btn_view_all_alerts_link"] button:hover,
    div[class*="st-key-btn_view_rec_details_link"] button:hover,
    div[data-testid*="btn_view_rec_details_link"] button:hover,
    div[class*="st-key-btn_run_sim_trigger_link"] button:hover,
    div[data-testid*="btn_run_sim_trigger_link"] button:hover {
        color: #0B3A5D !important;
        text-decoration: underline !important;
        background: transparent !important;
    }

    div[class*="st-key-btn_rec_act_"] button,
    div[data-testid*="btn_rec_act_"] button {
        padding: 0.2rem 2px !important;
        min-height: 28px !important;
        height: 28px !important;
        border-radius: 6px !important;
        width: 100% !important;
    }

    div[class*="st-key-btn_rec_act_"] button div,
    div[data-testid*="btn_rec_act_"] button div,
    div[class*="st-key-btn_rec_act_"] button p,
    div[data-testid*="btn_rec_act_"] button p {
        font-size: 0.65rem !important;
        font-weight: 600 !important;
        line-height: 1 !important;
        margin: 0 !important;
        letter-spacing: -0.2px !important;
        white-space: nowrap !important;
        overflow: visible !important;
        text-overflow: clip !important;
    }

    div[class*="st-key-btn_rec_act_ack"] button,
    div[data-testid*="btn_rec_act_ack"] button {
        border: 1px solid #CBD5E1 !important;
        background: #FFFFFF !important;
    }
    div[class*="st-key-btn_rec_act_ack"] button p,
    div[data-testid*="btn_rec_act_ack"] button p {
        color: #334155 !important;
    }
    div[class*="st-key-btn_rec_act_ack"] button:hover,
    div[data-testid*="btn_rec_act_ack"] button:hover {
        border-color: #94A3B8 !important;
        background: #F1F5F9 !important;
    }

    div[class*="st-key-btn_rec_act_assign"] button,
    div[data-testid*="btn_rec_act_assign"] button {
        border: 1px solid #8FD4D8 !important;
        background: #E8F4FD !important;
    }
    div[class*="st-key-btn_rec_act_assign"] button p,
    div[data-testid*="btn_rec_act_assign"] button p {
        color: #0C4A6E !important;
    }
    div[class*="st-key-btn_rec_act_assign"] button:hover,
    div[data-testid*="btn_rec_act_assign"] button:hover {
        border-color: #1D6FD8 !important;
        background: #D0EFF1 !important;
    }

    div[class*="st-key-btn_rec_act_approve"] button,
    div[data-testid*="btn_rec_act_approve"] button {
        border: none !important;
        background: #16A34A !important;
    }
    div[class*="st-key-btn_rec_act_approve"] button p,
    div[data-testid*="btn_rec_act_approve"] button p {
        color: #FFFFFF !important;
        font-weight: 700 !important;
    }
    div[class*="st-key-btn_rec_act_approve"] button:hover,
    div[data-testid*="btn_rec_act_approve"] button:hover {
        background: #15803D !important;
    }

    div[class*="st-key-btn_rec_act_resolve"] button,
    div[data-testid*="btn_rec_act_resolve"] button {
        border: 1px solid #CBD5E1 !important;
        background: #FFFFFF !important;
    }
    div[class*="st-key-btn_rec_act_resolve"] button p,
    div[data-testid*="btn_rec_act_resolve"] button p {
        color: #475569 !important;
    }
    div[class*="st-key-btn_rec_act_resolve"] button:hover,
    div[data-testid*="btn_rec_act_resolve"] button:hover {
        border-color: #94A3B8 !important;
        background: #F1F5F9 !important;
    }

    div[class*="st-key-sim_trigger_card_"] button,
    div[data-testid*="sim_trigger_card_"] button {
        border-radius: 8px !important;
        padding: 0.5rem 0.75rem !important;
        text-align: left !important;
        width: 100% !important;
        white-space: pre-line !important;
        line-height: 1.35 !important;
        margin-bottom: 0.35rem !important;
        box-shadow: none !important;
    }
    div[class*="st-key-sim_trigger_card_ed"] button,
    div[data-testid*="sim_trigger_card_ed"] button {
        background: #FEF2F2 !important;
        border: 1px solid #FEE2E2 !important;
        color: #DC2626 !important;
    }
    div[class*="st-key-sim_trigger_card_ed"] button:hover,
    div[data-testid*="sim_trigger_card_ed"] button:hover {
        border-color: #FCA5A5 !important;
        background: #FEE2E2 !important;
    }
    div[class*="st-key-sim_trigger_card_icu"] button,
    div[data-testid*="sim_trigger_card_icu"] button {
        background: #FFFBEB !important;
        border: 1px solid #FEF3C7 !important;
        color: #D97706 !important;
    }
    div[class*="st-key-sim_trigger_card_icu"] button:hover,
    div[data-testid*="sim_trigger_card_icu"] button:hover {
        border-color: #FCD34D !important;
        background: #FEF3C7 !important;
    }
    div[class*="st-key-sim_trigger_card_staff"] button,
    div[data-testid*="sim_trigger_card_staff"] button {
        background: #F5F3FF !important;
        border: 1px solid #EDE9FE !important;
        color: #7C3AED !important;
    }
    div[class*="st-key-sim_trigger_card_staff"] button:hover,
    div[data-testid*="sim_trigger_card_staff"] button:hover {
        border-color: #C4B5FD !important;
        background: #EDE9FE !important;
    }

    /* ============================================================
       ENTERPRISE SETTINGS & ACCESS MANAGEMENT (.vo-set-*)
       ============================================================ */
    .stApp:has(.vo-set-hero) {
        background: #F4F8FD !important;
    }
    .stApp:has(.vo-set-hero) [data-testid="stMainBlockContainer"] {
        max-width: 1340px !important;
        margin: 0 auto !important;
        padding: 1rem 1.75rem 2.25rem 1.75rem !important;
    }
    .stApp:has(.vo-set-hero) button[kind="primary"],
    .stApp:has(.vo-set-hero) button[data-testid="baseButton-primary"] {
        background: #0C4A6E !important;
        border: 1px solid #0C4A6E !important;
        color: #FFFFFF !important;
        box-shadow: 0 3px 10px rgba(12, 74, 110, 0.20) !important;
        transition: background-color 160ms ease, box-shadow 160ms ease !important;
    }
    .stApp:has(.vo-set-hero) button[kind="primary"] *,
    .stApp:has(.vo-set-hero) button[data-testid="baseButton-primary"] * {
        color: #FFFFFF !important;
    }
    .stApp:has(.vo-set-hero) button[kind="primary"]:hover,
    .stApp:has(.vo-set-hero) button[data-testid="baseButton-primary"]:hover {
        background: #0B3A5D !important;
        border-color: #0B3A5D !important;
        box-shadow: 0 5px 14px rgba(0, 87, 94, 0.26) !important;
    }
    .stApp:has(.vo-set-hero) [data-testid="stMain"] button[kind="secondary"],
    .stApp:has(.vo-set-hero) [data-testid="stMain"] button[data-testid="baseButton-secondary"] {
        background: #FFFFFF !important;
        border: 1px solid #1D6FD8 !important;
        color: #0C4A6E !important;
        box-shadow: 0 1px 3px rgba(12, 58, 104, 0.04) !important;
        transition: border-color 160ms ease, background 160ms ease, box-shadow 160ms ease !important;
    }
    .stApp:has(.vo-set-hero) [data-testid="stMain"] button[kind="secondary"]:hover,
    .stApp:has(.vo-set-hero) [data-testid="stMain"] button[data-testid="baseButton-secondary"]:hover {
        background: #E8F4FD !important;
        border-color: #0C4A6E !important;
        box-shadow: 0 3px 10px rgba(29, 111, 216, 0.12) !important;
    }
    .stApp:has(.vo-set-hero) [data-testid="stMain"] button[kind="secondary"] p,
    .stApp:has(.vo-set-hero) [data-testid="stMain"] button[kind="primary"] p {
        white-space: nowrap !important;
        word-break: normal !important;
    }
    .stApp:has(.vo-set-hero) input:focus,
    .stApp:has(.vo-set-hero) [data-baseweb="input"]:focus-within,
    .stApp:has(.vo-set-hero) [data-baseweb="select"]:focus-within {
        border-color: #1D6FD8 !important;
        box-shadow: 0 0 0 3px rgba(14, 165, 233, 0.16) !important;
    }

    /* Slider track inside Light Mode Settings */
    .stApp:has(.vo-set-hero) div[data-testid="stSlider"] div[role="slider"] {
        background-color: #1D6FD8 !important;
        border-color: #FFFFFF !important;
        box-shadow: 0 0 0 3px rgba(14, 165, 233, 0.25) !important;
    }
    .stApp:has(.vo-set-hero) div[data-testid="stSlider"] div[class*="StyledTrack"] {
        background-color: #CFE0F2 !important;
    }
    .stApp:has(.vo-set-hero) div[data-testid="stSlider"] div[class*="StyledTrack"] > div {
        background-color: #0EA5E9 !important;
    }

    /* Clean segmented pill tablist inside Settings */
    .stApp:has(.vo-set-hero) [data-baseweb="tab-highlight"],
    .stApp:has(.vo-set-hero) [data-baseweb="tab-border"] {
        display: none !important;
    }
    .stApp:has(.vo-set-hero) [data-baseweb="tab-list"] {
        background: #FFFFFF !important;
        border: 1px solid #CFE0F2 !important;
        border-radius: 12px !important;
        padding: 0.32rem 0.4rem !important;
        gap: 0.35rem !important;
        box-shadow: var(--vo-shadow-sm) !important;
        margin-bottom: 0.9rem !important;
    }
    .stApp:has(.vo-set-hero) button[data-baseweb="tab"] {
        border-radius: 8px !important;
        padding: 0.48rem 0.95rem !important;
        font-weight: 600 !important;
        font-size: 0.84rem !important;
        color: #64748B !important;
        border: none !important;
        transition: background 160ms ease, color 160ms ease !important;
    }
    .stApp:has(.vo-set-hero) button[data-baseweb="tab"]:hover {
        background: #E8F4FD !important;
        color: #0C4A6E !important;
    }
    .stApp:has(.vo-set-hero) button[data-baseweb="tab"][aria-selected="true"] {
        background: #0C4A6E !important;
        color: #FFFFFF !important;
        box-shadow: 0 3px 10px rgba(12, 74, 110, 0.22) !important;
    }
    .stApp:has(.vo-set-hero) button[data-baseweb="tab"][aria-selected="true"] * {
        color: #FFFFFF !important;
    }

    /* Unified Hero Banner Container */
    div[class*="st-key-panel_settings_hero_shell"] {
        background: linear-gradient(135deg, #E8F4FD 0%, #FFFFFF 100%) !important;
        border: 1px solid #CFE0F2 !important;
        border-left: 4px solid #0EA5E9 !important;
        border-radius: 12px !important;
        padding: 0.95rem 1.35rem !important;
        margin-bottom: 0.95rem !important;
        box-shadow: var(--vo-shadow-sm) !important;
    }
    div[class*="st-key-panel_settings_hero_shell"] > div[data-testid="stVerticalBlockBorderWrapper"] {
        border: none !important;
        padding: 0 !important;
        background: transparent !important;
    }
    .vo-set-hero {
        position: relative;
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 1rem;
    }
    .vo-set-hero-left {
        display: flex;
        align-items: center;
        gap: 0.95rem;
        min-width: 0;
    }
    .vo-set-hero-gear {
        width: 46px;
        height: 46px;
        border-radius: 12px;
        background: linear-gradient(135deg, #1D6FD8 0%, #0C4A6E 100%);
        color: #FFFFFF;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
        box-shadow: 0 6px 14px rgba(12, 74, 110, 0.22);
    }
    .vo-set-hero-art {
        display: flex;
        align-items: center;
        flex-shrink: 0;
        opacity: 0.92;
    }
    .vo-set-eyebrow {
        display: inline-flex;
        align-items: center;
        gap: 0.45rem;
        font-size: 0.68rem;
        font-weight: 700;
        letter-spacing: 0.07em;
        text-transform: uppercase;
        color: #0C4A6E;
        background: #FFFFFF;
        border: 1px solid #9EC5EA;
        border-radius: 999px;
        padding: 0.18rem 0.62rem;
        margin-bottom: 0.32rem;
    }
    .vo-set-title {
        font-size: 1.48rem;
        font-weight: 800;
        letter-spacing: -0.025em;
        color: #0F223A;
        margin: 0 0 0.18rem 0;
        line-height: 1.2;
    }
    .vo-set-subtitle {
        font-size: 0.84rem;
        color: #64748B;
        margin: 0;
        line-height: 1.45;
    }
    .vo-set-hero-badges {
        display: flex;
        flex-wrap: wrap;
        gap: 0.42rem;
        margin-top: 0.55rem;
    }
    .vo-set-meta-chip {
        display: inline-flex;
        align-items: center;
        gap: 0.35rem;
        font-size: 0.71rem;
        font-weight: 600;
        color: #0F223A;
        background: #FFFFFF;
        border: 1px solid #CFE0F2;
        border-radius: 8px;
        padding: 0.2rem 0.55rem;
    }
    .vo-set-meta-chip.teal {
        color: #0C4A6E;
        background: #E8F4FD;
        border-color: #9EC5EA;
    }
    .vo-set-meta-chip.blue {
        color: #0284C7;
        background: #E0F2FE;
        border-color: #BAE6FD;
    }

    /* 4 Clean KPI Cards */
    .vo-set-kpi-grid {
        display: grid;
        grid-template-columns: repeat(4, minmax(0, 1fr));
        gap: 0.9rem;
        margin: 0.15rem 0 1.05rem 0;
    }
    .vo-set-kpi-card {
        position: relative;
        background: #FFFFFF;
        border: 1px solid #CFE0F2;
        border-radius: 12px;
        padding: 1rem 1.1rem 0.95rem 1.1rem;
        box-shadow: var(--vo-shadow-sm);
        transition: transform 200ms ease, box-shadow 200ms ease, border-color 200ms ease;
    }
    .vo-set-kpi-card.accent-blue,
    .vo-set-kpi-card.accent-indigo,
    .vo-set-kpi-card.accent-teal,
    .vo-set-kpi-card.accent-emerald { background: #FFFFFF; }

    .vo-set-kpi-card:hover,
    .vo-set-kpi-card:focus-within {
        transform: translateY(-2px);
        box-shadow: var(--vo-shadow-md);
        border-color: #0EA5E9;
    }

    .vo-set-kpi-top {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 0.6rem;
        margin-bottom: 0.5rem;
    }
    .vo-set-kpi-label {
        font-size: 0.73rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        color: #64748B;
    }
    .vo-set-kpi-icon {
        width: 36px;
        height: 36px;
        border-radius: 50%;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
        color: #0C4A6E;
        background: #E8F4FD;
        border: 1px solid #9EC5EA;
    }
    .vo-set-kpi-card.accent-indigo .vo-set-kpi-icon {
        background: #E8F4FD;
        color: #0C4A6E;
    }
    .vo-set-kpi-card.accent-teal .vo-set-kpi-icon {
        background: #E0F2FE;
        color: #0284C7;
        border-color: #BAE6FD;
    }
    .vo-set-kpi-card.accent-emerald .vo-set-kpi-icon {
        background: #DCFCE7;
        color: #16A34A;
        border-color: #BBF7D0;
    }
    .vo-set-kpi-value {
        font-size: 1.72rem;
        font-weight: 800;
        letter-spacing: -0.025em;
        color: #0F223A;
        line-height: 1.15;
        margin-bottom: 0.3rem;
    }
    .vo-set-kpi-value.compact {
        font-size: 1.05rem;
        line-height: 1.3;
        padding-top: 0.25rem;
        padding-bottom: 0.22rem;
    }
    .vo-set-kpi-foot {
        display: flex;
        align-items: center;
        gap: 0.35rem;
        font-size: 0.74rem;
        font-weight: 500;
        color: #64748B;
    }
    .vo-set-kpi-dot {
        width: 7px;
        height: 7px;
        border-radius: 50%;
        background: #16A34A;
        flex-shrink: 0;
    }

    /* Enterprise Glass Section Cards & Equal-Height Left/Right Alignment */
    [data-testid="stHorizontalBlock"]:has(div[class*="st-key-panel_settings_lang"]),
    [data-testid="stHorizontalBlock"]:has(div[class*="st-key-panel_settings_audio"]),
    [data-testid="stHorizontalBlock"]:has(div[class*="st-key-panel_settings_directory"]),
    [data-testid="stHorizontalBlock"]:has(div[class*="st-key-panel_settings_provision_form"]) {
        align-items: stretch !important;
    }
    [data-testid="stHorizontalBlock"]:has(div[class*="st-key-panel_settings_lang"]) > [data-testid="stColumn"] > div,
    [data-testid="stHorizontalBlock"]:has(div[class*="st-key-panel_settings_audio"]) > [data-testid="stColumn"] > div,
    [data-testid="stHorizontalBlock"]:has(div[class*="st-key-panel_settings_directory"]) > [data-testid="stColumn"]:first-child > div,
    [data-testid="stHorizontalBlock"]:has(div[class*="st-key-panel_settings_provision_form"]) > [data-testid="stColumn"] > div {
        height: 100% !important;
    }
    div[class*="st-key-panel_settings_lang"],
    div[class*="st-key-panel_settings_tour"],
    div[class*="st-key-panel_settings_audio"],
    div[class*="st-key-panel_settings_alert_test"],
    div[class*="st-key-panel_settings_directory"],
    div[class*="st-key-panel_settings_provision_form"],
    div[class*="st-key-panel_settings_provision_scope"] {
        height: 100% !important;
    }
    div[class*="st-key-panel_settings_password"] {
        margin-bottom: 0 !important;
    }
    div[class*="st-key-panel_settings_"]:not([class*="panel_settings_hero_shell"]) {
        background: #FFFFFF !important;
        border: 1px solid #CFE0F2 !important;
        border-radius: 12px !important;
        padding: 1.15rem 1.25rem !important;
        box-shadow: var(--vo-shadow-sm) !important;
        margin-bottom: 0.9rem !important;
    }
    div[class*="st-key-panel_settings_"] > div[data-testid="stVerticalBlockBorderWrapper"] {
        border: none !important;
        padding: 0 !important;
        background: transparent !important;
    }
    div[class*="st-key-panel_settings_password"] {
        border-color: #9EC5EA !important;
        background: #FFFFFF !important;
    }

    .vo-set-section-head {
        display: flex;
        align-items: flex-start;
        justify-content: space-between;
        gap: 0.75rem;
        margin-bottom: 0.7rem;
        padding-bottom: 0.6rem;
        border-bottom: 1px solid #CFE0F2;
    }
    .vo-set-section-title {
        font-size: 0.99rem;
        font-weight: 700;
        color: #0F223A;
        letter-spacing: -0.015em;
        margin: 0 0 0.12rem 0;
    }
    .vo-set-section-desc {
        font-size: 0.79rem;
        color: #64748B;
        margin: 0;
    }
    .vo-set-section-badge {
        display: inline-flex;
        align-items: center;
        font-size: 0.68rem;
        font-weight: 700;
        letter-spacing: 0.04em;
        text-transform: uppercase;
        padding: 0.2rem 0.58rem;
        border-radius: 999px;
        background: #F4F8FD;
        color: #475569;
        border: 1px solid #CFE0F2;
        white-space: nowrap;
    }
    .vo-set-section-badge.blue {
        background: #E8F4FD;
        color: #0C4A6E;
        border-color: #9EC5EA;
    }
    .vo-set-section-badge.teal {
        background: #DCFCE7;
        color: #15803D;
        border-color: #BBF7D0;
    }

    /* 3 Selectable Language Cards wrapping settings_language_radio */
    div[class*="st-key-settings_language_radio"] div[role="radiogroup"] {
        display: grid !important;
        grid-template-columns: repeat(3, minmax(0, 1fr)) !important;
        gap: 0.55rem !important;
        width: 100% !important;
    }
    div[class*="st-key-settings_language_radio"] div[role="radiogroup"] label {
        position: relative !important;
        display: flex !important;
        align-items: center !important;
        gap: 0.48rem !important;
        padding: 0.65rem 1.7rem 0.65rem 0.68rem !important;
        margin: 0 !important;
        background: #F4F8FD !important;
        border: 1.5px solid #CFE0F2 !important;
        border-radius: 10px !important;
        cursor: pointer !important;
        transition: border-color 160ms ease, box-shadow 160ms ease, background 160ms ease !important;
    }
    div[class*="st-key-settings_language_radio"] div[role="radiogroup"] label:hover {
        border-color: #1D6FD8 !important;
        background: #FFFFFF !important;
    }
    div[class*="st-key-settings_language_radio"] div[role="radiogroup"] label:has(input:checked) {
        background: #E8F4FD !important;
        border: 1.8px solid #0C4A6E !important;
        box-shadow: 0 3px 10px rgba(12, 74, 110, 0.12) !important;
    }
    div[class*="st-key-settings_language_radio"] div[role="radiogroup"] > *:nth-child(1) label::before,
    div[class*="st-key-settings_language_radio"] div[role="radiogroup"] > label:nth-of-type(1)::before { content: "EN"; }
    div[class*="st-key-settings_language_radio"] div[role="radiogroup"] > *:nth-child(2) label::before,
    div[class*="st-key-settings_language_radio"] div[role="radiogroup"] > label:nth-of-type(2)::before { content: "తె"; }
    div[class*="st-key-settings_language_radio"] div[role="radiogroup"] > *:nth-child(3) label::before,
    div[class*="st-key-settings_language_radio"] div[role="radiogroup"] > label:nth-of-type(3)::before { content: "हि"; }
    div[class*="st-key-settings_language_radio"] div[role="radiogroup"] label::before {
        width: 24px;
        height: 24px;
        border-radius: 7px;
        background: #CFE0F2;
        color: #0F223A;
        font-size: 0.68rem;
        font-weight: 800;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
    }
    div[class*="st-key-settings_language_radio"] div[role="radiogroup"] label:has(input:checked)::before {
        background: #0C4A6E;
        color: #FFFFFF;
    }
    div[class*="st-key-settings_language_radio"] div[role="radiogroup"] label:has(input:checked)::after {
        content: "✓";
        position: absolute;
        right: 0.5rem;
        top: 50%;
        transform: translateY(-50%);
        width: 17px;
        height: 17px;
        border-radius: 50%;
        background: #0C4A6E;
        color: #FFFFFF;
        font-size: 0.66rem;
        font-weight: 800;
        display: inline-flex;
        align-items: center;
        justify-content: center;
    }
    div[class*="st-key-settings_language_radio"] div[role="radiogroup"] label p {
        font-weight: 700 !important;
        font-size: 0.8rem !important;
        color: #0F223A !important;
        margin: 0 !important;
    }
    div[class*="st-key-settings_language_radio"] div[role="radiogroup"] label:has(input:checked) p {
        color: #0C4A6E !important;
    }

    /* User Profile Banner & Pills */
    .vo-set-user-banner {
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        justify-content: space-between;
        gap: 0.75rem;
        padding: 0.8rem 0.95rem;
        border-radius: 10px;
        background: #E8F4FD;
        border: 1px solid #9EC5EA;
        margin-bottom: 0.8rem;
    }
    .vo-set-user-id {
        display: flex;
        align-items: center;
        gap: 0.7rem;
    }
    .vo-set-avatar {
        width: 40px;
        height: 40px;
        border-radius: 50%;
        background: linear-gradient(135deg, #1D6FD8 0%, #0C4A6E 100%);
        color: #FFFFFF;
        font-weight: 800;
        font-size: 0.88rem;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
        box-shadow: 0 3px 8px rgba(12, 74, 110, 0.22);
    }
    .vo-set-status-pill {
        display: inline-flex;
        align-items: center;
        gap: 0.32rem;
        padding: 0.22rem 0.6rem;
        border-radius: 999px;
        font-size: 0.72rem;
        font-weight: 700;
    }
    .vo-set-status-pill.active {
        background: #DCFCE7;
        color: #15803D;
        border: 1px solid #BBF7D0;
    }
    .vo-set-status-pill.inactive {
        background: #FEE2E2;
        color: #DC2626;
        border: 1px solid #FCA5A5;
    }
    .vo-set-pill-row {
        display: flex;
        flex-wrap: wrap;
        gap: 0.42rem;
        margin: 0.35rem 0 0.7rem 0;
    }
    .vo-set-pill {
        display: inline-flex;
        align-items: center;
        gap: 0.32rem;
        font-size: 0.73rem;
        font-weight: 600;
        padding: 0.22rem 0.6rem;
        border-radius: 999px;
        background: #F4F8FD;
        color: #334155;
        border: 1px solid #CFE0F2;
    }
    .vo-set-pill.teal {
        background: #DCFCE7;
        color: #15803D;
        border-color: #BBF7D0;
    }
    .vo-set-pill.blue {
        background: #E8F4FD;
        color: #0C4A6E;
        border-color: #9EC5EA;
    }
    .vo-set-pill.amber {
        background: #FEF3C7;
        color: #B45309;
        border-color: #FDE68A;
    }
    .vo-set-pill.danger {
        background: #FEE2E2;
        color: #DC2626;
        border-color: #FCA5A5;
    }

    /* Password Complexity Validation Grid */
    .vo-pw-check-grid {
        display: grid;
        grid-template-columns: repeat(2, minmax(0, 1fr));
        gap: 0.38rem 0.75rem;
        padding: 0.68rem 0.85rem;
        margin: 0.4rem 0 0.7rem 0;
        border-radius: 10px;
        background: #F4F8FD;
        border: 1px solid #CFE0F2;
    }
    .vo-pw-rule {
        display: flex;
        align-items: center;
        gap: 0.38rem;
        font-size: 0.75rem;
        font-weight: 600;
        color: #64748B;
    }
    .vo-pw-rule.is-ok { color: #16A34A; }
    .vo-pw-rule.is-bad { color: #DC2626; }

    /* Vertical Security & RBAC Timeline */
    .vo-audit-timeline {
        position: relative;
        padding-left: 1.7rem;
        margin-top: 0.5rem;
    }
    .vo-audit-timeline::before {
        content: "";
        position: absolute;
        left: 9px;
        top: 10px;
        bottom: 10px;
        width: 2px;
        background: linear-gradient(180deg, #0C4A6E 0%, #0EA5E9 60%, #CFE0F2 100%);
        border-radius: 2px;
    }
    .vo-audit-item {
        position: relative;
        margin-bottom: 0.7rem;
    }
    .vo-audit-item:last-child { margin-bottom: 0; }
    .vo-audit-node {
        position: absolute;
        left: -1.7rem;
        top: 0.8rem;
        width: 20px;
        height: 20px;
        border-radius: 50%;
        background: #ECFDF5;
        color: #16A34A;
        border: 1.5px solid #16A34A;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-size: 0.65rem;
        font-weight: 800;
    }
    .vo-audit-item.is-info .vo-audit-node { background: #E8F4FD; color: #0C4A6E; border-color: #1D6FD8; }
    .vo-audit-item.is-warning .vo-audit-node { background: #FFFBEB; color: #D97706; border-color: #F59E0B; }
    .vo-audit-item.is-security .vo-audit-node { background: #E0F2FE; color: #0284C7; border-color: #0284C7; }
    .vo-audit-item.is-alert .vo-audit-node { background: #FEF2F2; color: #DC2626; border-color: #DC2626; }
    .vo-audit-card {
        background: #FFFFFF;
        border: 1px solid #CFE0F2;
        border-radius: 10px;
        padding: 0.7rem 0.9rem;
        transition: border-color 160ms ease, box-shadow 160ms ease;
    }
    .vo-audit-card:hover {
        border-color: #0EA5E9;
        box-shadow: var(--vo-shadow-sm);
    }
    .vo-audit-top {
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        justify-content: space-between;
        gap: 0.5rem;
        margin-bottom: 0.3rem;
    }
    .vo-audit-action { font-size: 0.84rem; font-weight: 700; color: #0F223A; }
    .vo-audit-time { font-size: 0.72rem; font-weight: 600; color: #64748B; font-variant-numeric: tabular-nums; }
    .vo-audit-meta { display: flex; flex-wrap: wrap; align-items: center; gap: 0.38rem; font-size: 0.75rem; color: #475569; }
    .vo-audit-detail { margin-top: 0.32rem; font-size: 0.76rem; color: #475569; line-height: 1.4; word-break: break-word; }

    /* HL7 FHIR Monitoring & Health Gauge */
    .vo-fhir-health-wrap {
        display: grid;
        grid-template-columns: 185px 1fr;
        gap: 0.95rem;
        align-items: center;
        margin-bottom: 0.85rem;
    }
    .vo-fhir-ring-card {
        background: #FFFFFF;
        border: 1px solid #CFE0F2;
        border-radius: 12px;
        padding: 0.85rem;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        text-align: center;
    }
    .vo-fhir-status-card {
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        justify-content: space-between;
        gap: 0.85rem;
        padding: 0.9rem 1.1rem;
        border-radius: 12px;
        background: #E8F4FD;
        border: 1px solid #9EC5EA;
    }
    .vo-fhir-conn-badge {
        display: inline-flex;
        align-items: center;
        gap: 0.4rem;
        padding: 0.3rem 0.74rem;
        border-radius: 999px;
        font-size: 0.76rem;
        font-weight: 700;
    }
    .vo-fhir-conn-badge.online { background: #DCFCE7; color: #15803D; border: 1px solid #BBF7D0; }
    .vo-fhir-conn-badge.offline { background: #FEF3C7; color: #B45309; border: 1px solid #FDE68A; }
    .vo-fhir-kpi-grid {
        display: grid;
        grid-template-columns: repeat(4, minmax(0, 1fr));
        gap: 0.7rem;
        margin: 0.6rem 0 0 0;
    }
    .vo-fhir-kpi-box {
        background: #F4F8FD;
        border: 1px solid #CFE0F2;
        border-radius: 10px;
        padding: 0.7rem 0.85rem;
    }
    .vo-fhir-kpi-label { font-size: 0.70rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.04em; color: #64748B; margin-bottom: 0.18rem; }
    .vo-fhir-kpi-val { font-size: 1.2rem; font-weight: 800; color: #0F223A; }

    @supports not (backdrop-filter: blur(12px)) {
        .vo-set-hero, .vo-set-kpi-card, div[class*="st-key-panel_settings_"] { background: #FFFFFF !important; }
    }
    @media (max-width: 1024px) {
        .vo-set-kpi-grid, .vo-fhir-kpi-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    }
    @media (max-width: 768px) {
        .vo-set-hero { flex-direction: column; align-items: flex-start; padding: 1rem; }
        .vo-set-hero-art { display: none; }
        .vo-set-kpi-grid, .vo-fhir-kpi-grid, .vo-fhir-health-wrap, .vo-pw-check-grid { grid-template-columns: 1fr; }
        div[class*="st-key-settings_language_radio"] div[role="radiogroup"] { grid-template-columns: 1fr !important; }
    }
    @media (prefers-reduced-motion: reduce) {
        .vo-set-kpi-card, .vo-audit-card, div[class*="st-key-settings_language_radio"] div[role="radiogroup"] > label { transition: none !important; }
        .vo-set-kpi-card:hover, .vo-audit-card:hover, div[class*="st-key-settings_language_radio"] div[role="radiogroup"] > label:hover { transform: none !important; }
    }
    /* ============================================================
       PREMIUM 5-STEP GUIDED ONBOARDING TOUR (.vo-onb-*)
       ============================================================ */
    @keyframes voOnbBackdropIn {
        from { opacity: 0; backdrop-filter: blur(0px); -webkit-backdrop-filter: blur(0px); }
        to { opacity: 1; backdrop-filter: blur(9px); -webkit-backdrop-filter: blur(9px); }
    }
    @keyframes voOnbBackdropOut {
        from { opacity: 1; backdrop-filter: blur(9px); -webkit-backdrop-filter: blur(9px); }
        to { opacity: 0; backdrop-filter: blur(0px); -webkit-backdrop-filter: blur(0px); }
    }
    @keyframes voOnbPanelIn {
        from { opacity: 0; transform: scale(0.95) translateY(8px); }
        to { opacity: 1; transform: scale(1) translateY(0); }
    }
    @keyframes voOnbDialogOut {
        from { opacity: 1; transform: scale(1) translateY(0); }
        to { opacity: 0; transform: scale(0.96) translateY(6px); }
    }
    @keyframes voOutLeft {
        0% { opacity: 1; transform: translateX(0); }
        100% { opacity: 0; transform: translateX(-45px); }
    }
    @keyframes voOutRight {
        0% { opacity: 1; transform: translateX(0); }
        100% { opacity: 0; transform: translateX(45px); }
    }
    @keyframes voInFromRight {
        0% { opacity: 0; transform: translateX(45px); }
        100% { opacity: 1; transform: translateX(0); }
    }
    @keyframes voInFromLeft {
        0% { opacity: 0; transform: translateX(-45px); }
        100% { opacity: 1; transform: translateX(0); }
    }
    @keyframes voOnbChildIn {
        0% { opacity: 0; transform: translateY(7px); }
        100% { opacity: 1; transform: translateY(0); }
    }
    @keyframes voOnbConfettiBurst {
        0% { opacity: 1; transform: translate(0, 0) scale(1) rotate(0deg); }
        75% { opacity: 0.95; }
        100% { opacity: 0; transform: translate(var(--vo-tx, 28px), var(--vo-ty, -24px)) scale(0.45) rotate(var(--vo-rot, 160deg)); }
    }
    @keyframes voOnbFloat {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-4px); }
    }
    @keyframes voOnbPulseGlow {
        0%, 100% { box-shadow: 0 0 0 0 rgba(23, 105, 255, 0.28); }
        50% { box-shadow: 0 0 0 7px rgba(23, 105, 255, 0); }
    }
    @keyframes voOnbDrawLine {
        from { stroke-dashoffset: 320; }
        to { stroke-dashoffset: 0; }
    }
    @keyframes voOnbDashFlow {
        to { stroke-dashoffset: -28; }
    }
    @keyframes voOnbBarGrow {
        from { transform: scaleX(0); }
        to { transform: scaleX(1); }
    }
    @keyframes voOnbBellRing {
        0%, 100% { transform: rotate(0deg); }
        15% { transform: rotate(12deg); }
        30% { transform: rotate(-10deg); }
        45% { transform: rotate(7deg); }
        60% { transform: rotate(-4deg); }
        75% { transform: rotate(0deg); }
    }
    @keyframes voOnbWaveBar {
        0%, 100% { transform: scaleY(0.45); opacity: 0.7; }
        50% { transform: scaleY(1); opacity: 1; }
    }
    @keyframes voOnbPopCheck {
        0% { transform: scale(0.6); opacity: 0; }
        70% { transform: scale(1.14); opacity: 1; }
        100% { transform: scale(1); opacity: 1; }
    }
    @keyframes voOnbSparkle {
        0%, 100% { opacity: 0.25; transform: scale(0.85) translateY(0px); }
        50% { opacity: 1; transform: scale(1.15) translateY(-4px); }
    }

    [data-testid="stDialog"]:has(.vo-onb-root) {
        background: rgba(0, 56, 62, 0.52) !important;
        backdrop-filter: blur(8px) !important;
        -webkit-backdrop-filter: blur(8px) !important;
        animation: voOnbBackdropIn 280ms cubic-bezier(0.22, 1, 0.36, 1) forwards;
    }
    [data-testid="stDialog"].vo-onb-backdrop-closing,
    [data-baseweb="modal"].vo-onb-backdrop-closing {
        animation: voOnbBackdropOut 240ms cubic-bezier(0.22, 1, 0.36, 1) forwards !important;
    }
    [data-testid="stDialog"] > div:has(.vo-onb-root) {
        max-width: 980px !important;
        width: min(94vw, 980px) !important;
        margin: auto !important;
        background: transparent !important;
        border: none !important;
        box-shadow: none !important;
    }
    [data-testid="stDialog"] [role="dialog"]:has(.vo-onb-root) {
        max-width: 100% !important;
        width: 100% !important;
        background: #FFFFFF !important;
        border: 1px solid #CFE0F2 !important;
        border-radius: 16px !important;
        box-shadow: 0 24px 60px rgba(0, 56, 62, 0.28) !important;
        padding: 0.4rem 0.6rem 0.65rem 0.6rem !important;
        animation: voOnbPanelIn 320ms cubic-bezier(0.22, 1, 0.36, 1) forwards;
    }
    [data-testid="stDialog"] [role="dialog"].vo-onb-closing {
        animation: voOnbDialogOut 240ms cubic-bezier(0.22, 1, 0.36, 1) forwards !important;
    }
    [data-testid="stDialog"]:has(.vo-onb-root) [data-testid="stDialogHeader"],
    [data-testid="stDialog"] [role="dialog"]:has(.vo-onb-root) > div:first-child button[aria-label="Close"] {
        color: #475569 !important;
    }

    .vo-onb-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        flex-wrap: wrap;
        gap: 0.75rem;
        margin-bottom: 0.65rem;
    }
    .vo-onb-brand {
        display: flex;
        align-items: center;
        gap: 0.65rem;
    }
    .vo-onb-brand-text {
        font-size: 1.05rem;
        font-weight: 800;
        letter-spacing: -0.02em;
        color: #0F223A;
        line-height: 1.15;
    }
    .vo-onb-brand-sub {
        font-size: 0.73rem;
        font-weight: 600;
        color: #64748B;
    }
    .vo-onb-step-pill {
        background: #E8F4FD;
        color: #0C4A6E;
        border: 1px solid #9EC5EA;
        font-size: 0.76rem;
        font-weight: 800;
        padding: 0.28rem 0.8rem;
        border-radius: 999px;
        letter-spacing: 0.02em;
    }

    /* Animated 5-Step Progress Track & Labels */
    .vo-onb-prog-track {
        width: 100%;
        height: 6px;
        border-radius: 999px;
        background: #CFE0F2;
        overflow: hidden;
        margin-bottom: 0.65rem;
    }
    .vo-onb-prog-fill {
        height: 100%;
        border-radius: 999px;
        background: linear-gradient(90deg, #0C4A6E 0%, #0EA5E9 65%, #16A34A 100%);
        transition: width 440ms cubic-bezier(0.22, 1, 0.36, 1);
    }
    .vo-onb-stepper {
        display: grid;
        grid-template-columns: repeat(5, minmax(0, 1fr));
        gap: 0.4rem;
        margin-bottom: 0.85rem;
    }
    .vo-onb-step-node {
        display: flex;
        align-items: center;
        gap: 0.38rem;
        padding: 0.36rem 0.5rem;
        border-radius: 10px;
        background: #F4F8FD;
        border: 1px solid #CFE0F2;
        font-size: 0.71rem;
        color: #64748B;
        font-weight: 600;
        min-width: 0;
        cursor: pointer;
        user-select: none;
        transition: all 300ms ease;
    }
    .vo-onb-step-node:hover:not(.is-active) {
        background: #E8F4FD;
        border-color: #1D6FD8;
        color: #0C4A6E;
    }
    .vo-onb-step-node.is-active {
        background: #0C4A6E;
        border-color: #0C4A6E;
        color: #FFFFFF;
        font-weight: 700;
        box-shadow: 0 3px 10px rgba(12, 74, 110, 0.24);
    }
    .vo-onb-step-node.is-done {
        background: #DCFCE7;
        border-color: #BBF7D0;
        color: #15803D;
    }
    .vo-onb-step-badge {
        width: 19px;
        height: 19px;
        border-radius: 50%;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-size: 0.66rem;
        font-weight: 800;
        flex-shrink: 0;
        background: rgba(16, 35, 75, 0.08);
        color: #475569;
        transition: all 280ms cubic-bezier(0.22, 1, 0.36, 1);
    }
    .vo-onb-step-node.is-active .vo-onb-step-badge {
        background: rgba(255, 255, 255, 0.24);
        color: #FFFFFF;
    }
    .vo-onb-step-node.is-done .vo-onb-step-badge {
        background: #10B981;
        color: #FFFFFF;
    }
    .vo-onb-step-lbl {
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
    }

    .vo-onb-root {
        position: relative;
        isolation: isolate;
    }
    .vo-onb-ambient-bg {
        position: absolute;
        inset: -8px -12px;
        border-radius: 18px;
        pointer-events: none;
        z-index: -1;
        background:
            radial-gradient(circle at 16% 24%, rgba(23, 105, 255, 0.10), transparent 52%),
            radial-gradient(circle at 86% 74%, rgba(6, 182, 212, 0.10), transparent 50%);
        transition: opacity 650ms cubic-bezier(0.22, 1, 0.36, 1),
                    transform 650ms cubic-bezier(0.22, 1, 0.36, 1),
                    filter 650ms cubic-bezier(0.22, 1, 0.36, 1);
    }
    .vo-onb-root[data-onb-step="2"] .vo-onb-ambient-bg {
        transform: translate3d(10px, -4px, 0) scale(1.02);
        filter: hue-rotate(12deg);
    }
    .vo-onb-root[data-onb-step="3"] .vo-onb-ambient-bg {
        transform: translate3d(18px, 4px, 0) scale(1.03);
        filter: hue-rotate(28deg);
    }
    .vo-onb-root[data-onb-step="4"] .vo-onb-ambient-bg {
        transform: translate3d(-8px, 6px, 0) scale(1.02);
        filter: hue-rotate(-14deg);
    }
    .vo-onb-root[data-onb-step="5"] .vo-onb-ambient-bg {
        transform: translate3d(4px, -6px, 0) scale(1.04);
        filter: hue-rotate(-34deg) saturate(1.15);
    }

    /* Side-by-Side Stage with Canva-Style Layered Presentation Transitions */
    .vo-onb-viewport {
        position: relative;
        overflow: hidden;
        transition: height 420ms cubic-bezier(0.22, 1, 0.36, 1);
    }
    .vo-onb-panel {
        width: 100%;
        will-change: transform, opacity;
        transform-origin: center center;
    }
    .vo-onb-panel.is-hidden {
        display: none;
    }
    .vo-onb-panel.is-current {
        display: block;
        position: relative;
        z-index: 2;
    }
    .vo-onb-panel.is-exiting {
        display: block;
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        z-index: 1;
        pointer-events: none;
    }
    .vo-onb-panel.is-entering {
        display: block;
        position: relative;
        z-index: 2;
    }
    .vo-onb-stage {
        display: grid;
        grid-template-columns: 1.0fr 1.15fr;
        gap: 1.2rem;
        align-items: stretch;
        min-height: 304px;
        margin: 0.25rem 0 0.85rem 0;
    }

    .vo-onb-copy-card {
        background: #FFFFFF;
        border: 1px solid #CFE0F2;
        border-left: 5px solid #0EA5E9;
        border-radius: 12px;
        padding: 1.15rem 1.2rem;
        display: flex;
        flex-direction: column;
        justify-content: center;
        box-shadow: var(--vo-shadow-sm);
    }
    .vo-onb-icon-orb {
        width: 46px;
        height: 46px;
        border-radius: 12px;
        background: #E8F4FD;
        border: 1px solid #9EC5EA;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-size: 1.45rem;
        margin-bottom: 0.65rem;
        animation: voOnbFloat 3.6s ease-in-out infinite;
    }
    .vo-onb-title {
        margin: 0 0 0.45rem 0;
        color: #0F223A;
        font-weight: 800;
        font-size: 1.22rem;
        line-height: 1.25;
        letter-spacing: -0.02em;
    }
    .vo-onb-modules {
        display: flex;
        flex-wrap: wrap;
        gap: 0.36rem;
        margin: 0 0 0.7rem 0;
    }
    .vo-onb-mod-chip {
        display: inline-flex;
        align-items: center;
        background: #E8F4FD;
        color: #0C4A6E;
        border: 1px solid #9EC5EA;
        font-size: 0.72rem;
        font-weight: 700;
        padding: 0.18rem 0.56rem;
        border-radius: 7px;
    }
    .vo-onb-desc {
        margin: 0;
        color: #334155;
        font-size: 0.89rem;
        line-height: 1.62;
    }

    /* Visual Schematic Stage (Right Side) */
    .vo-onb-visual-card {
        position: relative;
        background: linear-gradient(145deg, #004E55 0%, #0C4A6E 60%, #1D6FD8 100%);
        border: 1px solid rgba(224, 242, 254, 0.25);
        border-radius: 12px;
        padding: 1rem 1.05rem;
        color: #FFFFFF;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        gap: 0.7rem;
        box-shadow: 0 10px 24px rgba(12, 58, 104, 0.20);
        overflow: hidden;
    }
    .vo-onb-visual-tag {
        display: inline-flex;
        align-items: center;
        gap: 0.38rem;
        font-size: 0.67rem;
        font-weight: 700;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        color: #E8F4FD;
        background: rgba(255, 255, 255, 0.14);
        border: 1px solid rgba(224, 242, 254, 0.32);
        border-radius: 999px;
        padding: 0.18rem 0.55rem;
        align-self: flex-start;
    }
    .vo-onb-wire-grid {
        display: grid;
        grid-template-columns: 118px 1fr;
        gap: 0.65rem;
        align-items: stretch;
    }
    .vo-onb-wire-side {
        background: rgba(255, 255, 255, 0.09);
        border: 1px solid rgba(224, 242, 254, 0.22);
        border-radius: 10px;
        padding: 0.5rem;
        display: flex;
        flex-direction: column;
        gap: 0.32rem;
    }
    .vo-onb-wire-nav {
        font-size: 0.64rem;
        font-weight: 600;
        color: #E8F4FD;
        padding: 0.24rem 0.38rem;
        border-radius: 6px;
        background: rgba(255, 255, 255, 0.06);
    }
    .vo-onb-wire-nav.is-lit {
        background: #0EA5E9;
        color: #FFFFFF;
        font-weight: 700;
        animation: voOnbPulseGlow 2.4s infinite;
    }
    .vo-onb-mini-panel {
        background: rgba(255, 255, 255, 0.10);
        border: 1px solid rgba(224, 242, 254, 0.22);
        border-radius: 10px;
        padding: 0.55rem 0.65rem;
    }
    .vo-onb-bar-track {
        height: 6px;
        border-radius: 999px;
        background: rgba(255, 255, 255, 0.18);
        overflow: hidden;
        margin-top: 0.28rem;
    }
    .vo-onb-bar-fill {
        height: 100%;
        border-radius: 999px;
        transform-origin: left center;
        animation: voOnbBarGrow 700ms cubic-bezier(0.22, 1, 0.36, 1) both;
    }
    .vo-onb-flow-row {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 0.35rem;
        flex-wrap: wrap;
        font-size: 0.68rem;
        font-weight: 700;
        color: #FFFFFF;
    }
    .vo-onb-flow-pill {
        background: rgba(255, 255, 255, 0.16);
        border: 1px solid rgba(224, 242, 254, 0.35);
        border-radius: 7px;
        padding: 0.2rem 0.45rem;
        color: #FFFFFF;
    }
    .vo-onb-draw-path {
        stroke-dasharray: 320;
        stroke-dashoffset: 320;
        animation: voOnbDrawLine 1.1s ease-out forwards;
    }
    .vo-onb-dash-flow {
        stroke-dasharray: 6 6;
        animation: voOnbDashFlow 1.6s linear infinite;
    }
    .vo-onb-bell-anim {
        display: inline-block;
        transform-origin: top center;
        animation: voOnbBellRing 2.4s ease-in-out infinite;
    }
    .vo-onb-wave {
        display: inline-flex;
        align-items: flex-end;
        gap: 3px;
        height: 16px;
    }
    .vo-onb-wave span {
        width: 3px;
        border-radius: 2px;
        background: #38BDF8;
        animation: voOnbWaveBar 950ms ease-in-out infinite;
    }
    .vo-onb-wave span:nth-child(2) { animation-delay: 140ms; height: 15px; }
    .vo-onb-wave span:nth-child(3) { animation-delay: 280ms; height: 10px; }
    .vo-onb-wave span:nth-child(4) { animation-delay: 420ms; height: 14px; }

    /* Step 5 Completion Banner */
    .vo-onb-done-banner {
        position: relative;
        margin-top: 0.85rem;
        padding: 0.7rem 0.9rem;
        border-radius: 12px;
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.14) 0%, rgba(6, 182, 212, 0.12) 100%);
        border: 1px solid rgba(16, 185, 129, 0.35);
        display: flex;
        align-items: center;
        gap: 0.65rem;
        color: #065F46;
        font-weight: 700;
        font-size: 0.83rem;
    }
    .vo-onb-done-check {
        width: 26px;
        height: 26px;
        border-radius: 50%;
        background: #10B981;
        color: #FFFFFF;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
        animation: voOnbPopCheck 450ms cubic-bezier(0.22, 1, 0.36, 1) both;
    }
    .vo-onb-sparkle {
        position: absolute;
        font-size: 0.75rem;
        color: #10B981;
        animation: voOnbSparkle 2s ease-in-out infinite;
    }
    .vo-onb-done-banner.is-celebrating {
        box-shadow: 0 0 0 4px rgba(16, 185, 129, 0.20);
        border-color: #10B981;
    }
    .vo-onb-done-banner.is-celebrating .vo-onb-done-check {
        transform: scale(1.12);
        transition: transform 240ms cubic-bezier(0.22, 1, 0.36, 1);
    }
    .vo-onb-confetti-layer {
        position: absolute;
        inset: 0;
        pointer-events: none;
        overflow: visible;
    }
    .vo-onb-confetti-piece {
        position: absolute;
        left: 24px;
        top: 50%;
        width: 7px;
        height: 7px;
        border-radius: 2px;
        animation: voOnbConfettiBurst 580ms cubic-bezier(0.22, 1, 0.36, 1) var(--vo-delay, 0ms) forwards;
    }

    /* Footer Controls Styling */
    .vo-onb-js-prev {
        width: 100%;
        min-height: 38px;
        border-radius: 10px;
        border: 1px solid #1D6FD8;
        background: #FFFFFF;
        color: #0C4A6E;
        font-size: 0.875rem;
        font-weight: 600;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        cursor: pointer;
        user-select: none;
        transition: all 160ms ease;
    }
    .vo-onb-js-prev:hover:not(:disabled) {
        border-color: #0C4A6E;
        color: #0B3A5D;
        background: #E8F4FD;
    }
    .vo-onb-js-prev:disabled,
    .vo-onb-js-prev.is-disabled {
        border-color: #E2E8F0;
        background: #F1F5F9;
        color: #94A3B8;
        cursor: not-allowed;
        box-shadow: none;
    }
    button.is-transition-locked {
        pointer-events: none;
    }
    div[class*="st-key-_onb_btn_commit_finish"] {
        position: fixed !important;
        left: -9999px !important;
        top: -9999px !important;
        width: 1px !important;
        height: 1px !important;
        opacity: 0 !important;
        overflow: hidden !important;
        pointer-events: none !important;
        margin: 0 !important;
        padding: 0 !important;
    }
    .vo-onb-btn-disabled {
        width: 100%;
        min-height: 38px;
        border-radius: 10px;
        border: 1px solid #E2E8F0;
        background: #F1F5F9;
        color: #94A3B8;
        font-size: 0.84rem;
        font-weight: 600;
        display: flex;
        align-items: center;
        justify-content: center;
        cursor: not-allowed;
        user-select: none;
    }
    .vo-onb-center-prog {
        text-align: center;
        font-size: 0.73rem;
        font-weight: 700;
        color: #64748B;
        margin-bottom: 0.2rem;
    }

    @media (max-width: 860px) {
        .vo-onb-stage {
            grid-template-columns: 1fr;
            min-height: 0;
        }
        .vo-onb-stepper {
            grid-template-columns: repeat(5, minmax(0, 1fr));
        }
        .vo-onb-step-lbl {
            display: none;
        }
        .vo-onb-step-node {
            justify-content: center;
            padding: 0.35rem;
        }
        .vo-onb-wire-grid {
            grid-template-columns: 1fr;
        }
    }
    @media (prefers-reduced-motion: reduce) {
        [data-testid="stDialog"]:has(.vo-onb-root),
        [data-testid="stDialog"].vo-onb-backdrop-closing,
        [data-testid="stDialog"] [role="dialog"]:has(.vo-onb-root),
        [data-testid="stDialog"] [role="dialog"].vo-onb-closing,
        .vo-onb-ambient-bg,
        .vo-onb-viewport,
        .vo-onb-panel,
        .vo-onb-panel *,
        .vo-onb-step-node,
        .vo-onb-step-badge,
        .vo-onb-stage,
        .vo-onb-icon-orb,
        .vo-onb-wire-nav.is-lit,
        .vo-onb-bar-fill,
        .vo-onb-draw-path,
        .vo-onb-dash-flow,
        .vo-onb-bell-anim,
        .vo-onb-wave span,
        .vo-onb-done-check,
        .vo-onb-sparkle,
        .vo-onb-confetti-piece,
        .vo-onb-prog-fill {
            animation: none !important;
            transition: none !important;
            stroke-dashoffset: 0 !important;
            transform: none !important;
        }
    }
    </style>
    """
    css = css.replace("VAR_SIDEBAR_AND_TOPNAV_CSS", get_sidebar_and_topnav_css())
    css = css.replace("VAR_BODY_BG", body_bg)
    css = css.replace("VAR_PANEL_BG", panel_bg)
    css = css.replace("VAR_BORDER_COLOR", border_color)
    css = css.replace("VAR_TEXT_PRIMARY", text_primary)
    css = css.replace("VAR_TEXT_SECONDARY", text_secondary)
    css = css.replace("VAR_CARD_SUB_BG", card_sub_bg)
    return css
