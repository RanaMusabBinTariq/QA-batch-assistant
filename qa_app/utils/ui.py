"""
ui.py - Premium UI. Simplified, reliable CSS.
"""
import streamlit as st

AUTHOR_NAME = "Rana Musab Bin Tariq"
AUTHOR_CREDENTIALS = "Pharm D · MSc Digital Health"
AUTHOR_LINKEDIN = "https://www.linkedin.com/in/rana-musab-bin-tariq-a70982152/"
AUTHOR_GITHUB = "https://github.com/RanaMusabBinTariq"
AUTHOR_EMAIL = "musabr81@gmail.com"

APP_NAME = "EyeCare QA"
APP_TAGLINE = "A simulated quality workflow for ophthalmic liquid medical devices."


def inject_global_css():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Fraunces:opsz,wght@9..144,400;9..144,500;9..144,600;9..144,700&display=swap');

        /* Soft gradient background */
        .stApp {
            background: linear-gradient(135deg, #FAFAFB 0%, #F5F3FF 50%, #FDF2F8 100%);
        }

        /* Editorial serif helper */
        .editorial {
            font-family: 'Fraunces', Georgia, serif;
            font-weight: 500;
            letter-spacing: -0.02em;
        }

        /* ===== HERO ===== */
        .hero {
            background: linear-gradient(135deg, #4F46E5 0%, #7C3AED 40%, #EC4899 80%, #06B6D4 100%);
            border-radius: 24px;
            padding: 56px 44px;
            color: white;
            margin-bottom: 32px;
            box-shadow: 0 20px 50px -20px rgba(99, 102, 241, 0.5);
        }
        .hero h1 {
            font-family: 'Fraunces', Georgia, serif;
            font-size: 3rem;
            font-weight: 600;
            margin: 0 0 12px 0;
            color: white;
            line-height: 1.1;
            letter-spacing: -0.03em;
        }
        .hero .subtitle {
            font-size: 1.15rem;
            opacity: 0.95;
            margin-bottom: 20px;
            color: white;
            max-width: 600px;
        }
        .hero .byline {
            display: inline-block;
            background: rgba(255, 255, 255, 0.18);
            padding: 10px 22px;
            border-radius: 999px;
            font-size: 0.95rem;
            color: white;
        }
        .hero .byline a {
            color: white;
            text-decoration: underline;
        }

        /* ===== PAGE HEADER ===== */
        .page-header {
            margin-bottom: 28px;
            padding-bottom: 18px;
            border-bottom: 1px solid #E2E8F0;
        }
        .page-header h1 {
            font-family: 'Fraunces', Georgia, serif;
            font-weight: 600;
            margin: 0 0 8px 0;
            font-size: 2.2rem;
            color: #0F172A;
            letter-spacing: -0.02em;
        }
        .page-header .page-sub {
            color: #64748B;
            font-size: 1rem;
        }

        /* ===== CARDS ===== */
        .glass-card {
            background: white;
            border: 1px solid #E2E8F0;
            border-radius: 16px;
            padding: 24px;
            margin-bottom: 16px;
            box-shadow: 0 1px 3px rgba(0,0,0,0.04);
            transition: box-shadow 0.2s, transform 0.2s;
        }
        .glass-card:hover {
            box-shadow: 0 10px 30px -10px rgba(15, 23, 42, 0.15);
            transform: translateY(-2px);
        }

        .feature-card {
            background: white;
            border: 1px solid #E2E8F0;
            border-radius: 16px;
            padding: 22px 20px;
            margin-bottom: 12px;
            height: 100%;
            transition: all 0.25s ease;
            position: relative;
            overflow: hidden;
        }
        .feature-card::before {
            content: '';
            position: absolute;
            top: 0; left: 0; right: 0;
            height: 3px;
            background: linear-gradient(90deg, #6366F1, #EC4899, #06B6D4);
            opacity: 0;
            transition: opacity 0.25s ease;
        }
        .feature-card:hover {
            border-color: #6366F1;
            box-shadow: 0 12px 28px -10px rgba(99, 102, 241, 0.25);
            transform: translateY(-3px);
        }
        .feature-card:hover::before {
            opacity: 1;
        }
        .feature-card .icon {
            font-size: 1.8rem;
            margin-bottom: 10px;
            transition: transform 0.25s ease;
        }
        .feature-card:hover .icon {
            transform: scale(1.15);
        }
        .feature-card h4 {
            margin: 4px 0 6px 0;
            font-size: 1.05rem;
            color: #0F172A;
            font-weight: 600;
        }
        .feature-card p {
            color: #64748B;
            font-size: 0.88rem;
            margin: 0;
            line-height: 1.55;
        }

        /* ===== METRIC CARDS ===== */
        .metric-card {
            background: white;
            border: 1px solid #E2E8F0;
            border-radius: 14px;
            padding: 18px 22px;
            transition: all 0.2s ease;
        }
        .metric-card:hover {
            border-color: #6366F1;
            transform: translateY(-2px);
        }
        .metric-card .metric-label {
            font-size: 0.74rem;
            color: #64748B;
            text-transform: uppercase;
            letter-spacing: 0.1em;
            font-weight: 600;
            margin-bottom: 8px;
        }
        .metric-card .metric-value {
            font-family: 'Fraunces', Georgia, serif;
            font-size: 2.1rem;
            font-weight: 600;
            color: #0F172A;
            line-height: 1;
        }
        .metric-card .metric-delta {
            font-size: 0.82rem;
            color: #10B981;
            margin-top: 6px;
            font-weight: 500;
        }
        .metric-card.warning { border-left: 3px solid #F59E0B; }
        .metric-card.danger { border-left: 3px solid #EF4444; }
        .metric-card.success { border-left: 3px solid #10B981; }
        .metric-card.info { border-left: 3px solid #6366F1; }

        /* ===== BADGES ===== */
        .badge {
            display: inline-block;
            padding: 4px 12px;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 600;
        }
        .badge-success { background: #D1FAE5; color: #065F46; }
        .badge-warning { background: #FEF3C7; color: #92400E; }
        .badge-danger { background: #FEE2E2; color: #991B1B; }
        .badge-info { background: #DBEAFE; color: #1E40AF; }
        .badge-neutral { background: #F1F5F9; color: #475569; }
        .badge-purple { background: #EDE9FE; color: #5B21B6; }

        /* ===== DECISION CARD ===== */
        .decision-card {
            border-radius: 20px;
            padding: 32px;
            margin: 20px 0;
            color: white;
            box-shadow: 0 20px 40px -16px rgba(0,0,0,0.25);
        }
        .decision-card .label {
            font-size: 0.82rem;
            text-transform: uppercase;
            letter-spacing: 0.14em;
            opacity: 0.9;
            margin-bottom: 10px;
            font-weight: 600;
        }
        .decision-card .verdict {
            font-family: 'Fraunces', Georgia, serif;
            font-size: 2.4rem;
            font-weight: 600;
            margin-bottom: 8px;
            letter-spacing: -0.02em;
        }
        .decision-card .reason {
            font-size: 1rem;
            opacity: 0.96;
            line-height: 1.55;
        }
        .decision-approved { background: linear-gradient(135deg, #10B981 0%, #059669 100%); }
        .decision-hold { background: linear-gradient(135deg, #EF4444 0%, #DC2626 100%); }
        .decision-review { background: linear-gradient(135deg, #F59E0B 0%, #D97706 100%); }

        /* ===== INFO BOXES ===== */
        .disclaimer-box {
            background: #FEF3C7;
            border-left: 4px solid #F59E0B;
            border-radius: 12px;
            padding: 16px 20px;
            margin: 16px 0;
            color: #78350F;
            font-size: 0.92rem;
            line-height: 1.65;
        }
        .info-box {
            background: #EEF2FF;
            border-left: 4px solid #6366F1;
            border-radius: 12px;
            padding: 14px 20px;
            margin: 12px 0;
            color: #312E81;
            font-size: 0.93rem;
            line-height: 1.65;
        }
        .teach-box {
            background: #F0F9FF;
            border-left: 4px solid #06B6D4;
            border-radius: 12px;
            padding: 16px 22px;
            margin: 12px 0;
            color: #0C4A6E;
            font-size: 0.95rem;
            line-height: 1.65;
        }

        /* ===== FOOTER ===== */
        .footer {
            margin-top: 50px;
            padding: 24px 0 16px 0;
            border-top: 1px solid #E2E8F0;
            text-align: center;
            color: #94A3B8;
            font-size: 0.85rem;
        }
        .footer a {
            color: #6366F1;
            text-decoration: none;
            font-weight: 500;
        }
        .footer a:hover {
            text-decoration: underline;
        }

        /* ===== STREAMLIT BUTTONS ===== */
        .stButton > button {
            border-radius: 10px;
            font-weight: 500;
            transition: all 0.2s ease;
        }
        .stButton > button:hover {
            transform: translateY(-1px);
        }
        .stButton > button[kind="primary"] {
            background: linear-gradient(135deg, #6366F1 0%, #8B5CF6 50%, #EC4899 100%);
            border: none;
            color: white;
            box-shadow: 0 6px 16px -3px rgba(99, 102, 241, 0.4);
        }
        .stButton > button[kind="primary"]:hover {
            box-shadow: 0 12px 28px -6px rgba(236, 72, 153, 0.5);
        }

        /* ===== PROGRESS ===== */
        .stProgress > div > div > div > div {
            background: linear-gradient(90deg, #6366F1, #EC4899, #06B6D4);
        }

        /* ===== QUEST CARDS ===== */
        .quest-card {
            background: linear-gradient(135deg, #1E1B4B 0%, #4C1D95 40%, #BE185D 100%);
            border-radius: 20px;
            padding: 28px;
            color: white;
            margin-bottom: 18px;
            box-shadow: 0 20px 40px -16px rgba(76, 29, 149, 0.4);
            transition: all 0.25s ease;
        }
        .quest-card:hover {
            transform: translateY(-4px);
            box-shadow: 0 28px 50px -16px rgba(76, 29, 149, 0.55);
        }
        .quest-card h3 {
            color: white;
            margin-top: 0;
            font-family: 'Fraunces', Georgia, serif;
            font-weight: 600;
        }

        /* XP bar */
        .xp-bar-container {
            background: #E2E8F0;
            border-radius: 999px;
            height: 10px;
            overflow: hidden;
            margin: 8px 0;
        }
        .xp-bar-fill {
            background: linear-gradient(90deg, #6366F1, #EC4899, #06B6D4);
            height: 100%;
            border-radius: 999px;
            transition: width 0.6s ease;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def page_header(title: str, subtitle: str = "", icon: str = ""):
    icon_html = f"{icon} " if icon else ""
    st.markdown(
        f'<div class="page-header"><h1>{icon_html}{title}</h1><div class="page-sub">{subtitle}</div></div>',
        unsafe_allow_html=True,
    )


def badge(text: str, variant: str = "neutral") -> str:
    return f'<span class="badge badge-{variant}">{text}</span>'


def status_badge(status: str) -> str:
    s = status.lower()
    m = {
        "approved": "success", "approved for qa release": "success",
        "ok": "success", "pass": "success", "ready": "success",
        "current": "success", "complete": "success", "closed": "success",
        "completed": "success",
        "hold": "danger", "fail": "danger", "blocked": "danger",
        "not ready": "danger", "release blocked": "danger",
        "missing": "danger", "training gap": "danger", "overdue": "danger",
        "critical": "danger", "high": "danger",
        "needs qa review": "warning", "qa review needed": "warning",
        "watchlist": "warning", "draft": "warning",
        "under review": "info", "in progress": "info",
        "open": "info", "minor": "info",
        "n/a": "neutral", "not required": "neutral",
        "documentation ready": "success",
    }
    return badge(status, m.get(s, "neutral"))


def metric_card(label: str, value, delta: str = "", variant: str = "info"):
    delta_html = f'<div class="metric-delta">{delta}</div>' if delta else ""
    st.markdown(
        f'<div class="metric-card {variant}"><div class="metric-label">{label}</div>'
        f'<div class="metric-value">{value}</div>{delta_html}</div>',
        unsafe_allow_html=True,
    )


def decision_card(verdict: str, reason: str, variant: str):
    st.markdown(
        f'<div class="decision-card decision-{variant}"><div class="label">QA Decision</div>'
        f'<div class="verdict">{verdict}</div><div class="reason">{reason}</div></div>',
        unsafe_allow_html=True,
    )


def disclaimer_box(text: str = None):
    if text is None:
        text = (
            "<strong>Educational portfolio project.</strong> Simulated QMS, not for real product release. "
            "Fictional data only."
        )
    st.markdown(f'<div class="disclaimer-box">{text}</div>', unsafe_allow_html=True)


def info_box(text: str):
    st.markdown(f'<div class="info-box">{text}</div>', unsafe_allow_html=True)


def teach_box(text: str):
    st.markdown(f'<div class="teach-box">{text}</div>', unsafe_allow_html=True)


def footer():
    st.markdown(
        f'<div class="footer">'
        f'Built by <strong>{AUTHOR_NAME}</strong> · '
        f'<a href="{AUTHOR_LINKEDIN}" target="_blank">LinkedIn</a> · '
        f'<a href="{AUTHOR_GITHUB}" target="_blank">GitHub</a> · '
        f'Educational simulation · Fictional data'
        f'</div>',
        unsafe_allow_html=True,
    )


def sidebar_branding():
    st.sidebar.markdown(
        f"""
        <div style="padding: 12px 6px 18px 6px; border-bottom: 1px solid #E2E8F0; margin-bottom: 14px;">
            <div style="font-family: 'Fraunces', Georgia, serif; font-weight: 600;
                        font-size: 1.2rem; color: #0F172A;">EyeCare QA</div>
            <div style="font-size: 0.76rem; color: #64748B; margin-top: 3px;">
                Ophthalmic Liquid Devices · Simulated
            </div>
            <div style="margin-top: 12px; padding: 10px 12px;
                        background: #EEF2FF; border-radius: 10px;
                        font-size: 0.78rem; color: #475569; line-height: 1.4;">
                Built by <strong style="color:#0F172A;">{AUTHOR_NAME}</strong><br>
                <a href="{AUTHOR_LINKEDIN}" target="_blank"
                   style="color:#6366F1; text-decoration:none; font-weight: 500;">
                    LinkedIn →
                </a>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def setup_page(page_title: str, icon: str = "📋"):
    st.set_page_config(
        page_title=f"{page_title} · EyeCare QA",
        page_icon=icon,
        layout="wide",
        initial_sidebar_state="expanded",
    )
    inject_global_css()
    sidebar_branding()
