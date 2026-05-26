"""
EyeCare QA — Home page entry point.
"""
import streamlit as st
from utils.ui import (
    setup_page, footer, info_box,
    AUTHOR_NAME, AUTHOR_CREDENTIALS, AUTHOR_LINKEDIN, AUTHOR_GITHUB,
    APP_NAME, APP_TAGLINE,
)

setup_page("Home", icon="🏠")

# ===== HERO =====
st.markdown(
    f"""
    <div class="hero">
        <h1>EyeCare QA</h1>
        <div class="subtitle">A simulated quality workflow for ophthalmic liquid medical devices —
        built to demonstrate practical understanding of EU MDR and ISO 13485.</div>
        <div class="byline">
            By <strong style="color:white;">{AUTHOR_NAME}</strong> ·
            <a href="{AUTHOR_LINKEDIN}" target="_blank">LinkedIn ↗</a>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ===== ABOUT — minimal, factual =====
col_a, col_b = st.columns([3, 2])

with col_a:
    st.markdown(
        """
        <div style="font-family: 'Fraunces', Georgia, serif; font-size: 1.6rem;
                    font-weight: 600; color: #0F172A; margin-bottom: 12px;
                    letter-spacing: -0.02em;">
            About this project
        </div>
        <div style="color: #334155; font-size: 1.02rem; line-height: 1.75;">
            I'm <strong>Rana Musab Bin Tariq</strong>, a Pharm D with experience across pharmacies,
            pharmaceutical manufacturing, and health insurance operations. I'm currently pursuing
            an MSc in Digital Health at Deggendorf Institute of Technology.
            <br><br>
            I built this app to learn EU MDR and ISO 13485 through practice — designing the
            workflow a Medical Device QA Officer would use for an ophthalmic liquid device, and
            teaching myself the regulations by writing about them in plain English.
            <br><br>
            <span style="color: #64748B;">Inspired by the QA Officer roles I'm currently exploring.
            <a href="/About" style="color: #6366F1; text-decoration: none; font-weight: 500;">
            See disclaimer →</a></span>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col_b:
    info_box(
        "<strong>🎯 What to look at first</strong><br>"
        "→ Try <strong>Batch Release</strong> with default values, then set pH = 7.6<br>"
        "→ Read <strong>MDR & ISO Academy</strong> for the regulatory foundation<br>"
        "→ Test yourself on <strong>QA Quest</strong>"
    )
    info_box(
        "<strong>⚡ The stack</strong><br>"
        "Python · Streamlit · pandas · Plotly · custom CSS. "
        "No database. Self-contained. Deployable on Streamlit Cloud free tier."
    )

st.markdown("<div style='height: 24px;'></div>", unsafe_allow_html=True)

# ===== WHAT'S INSIDE =====
st.markdown(
    """
    <div style="font-family: 'Fraunces', Georgia, serif; font-size: 1.6rem;
                font-weight: 600; color: #0F172A; margin: 8px 0 16px 0;
                letter-spacing: -0.02em;">
        What's inside
    </div>
    """,
    unsafe_allow_html=True,
)

features = [
    ("🏭", "Batch Release Workflow",
     "End-to-end QA decision: specifications, documentation, deviations → release verdict."),
    ("⚠️", "Deviation & CAPA",
     "Structured deviation reports + CAPA lifecycle with overdue detection."),
    ("📋", "QMS Documents",
     "SOPs, document control, and the training matrix in one view."),
    ("🌍", "Supplier & Post-Market",
     "Supplier qualification, complaints, vigilance, and label/IFU readiness."),
    ("📊", "Audit & Metrics",
     "Audit-readiness score with QA trend charts across batches and deviations."),
    ("🎓", "MDR & ISO Academy",
     "Plain-English course on EU MDR and ISO 13485 — built for beginners."),
    ("🎮", "QA Quest",
     "Scenario-based quiz with three difficulty levels."),
    ("ℹ️", "About",
     "Background, technology, disclaimer, and contact."),
]

cols_per_row = 4
for i in range(0, len(features), cols_per_row):
    row = st.columns(cols_per_row)
    for j, (icon, title, desc) in enumerate(features[i:i+cols_per_row]):
        with row[j]:
            st.markdown(
                f"""
                <div class="feature-card">
                    <div class="icon">{icon}</div>
                    <h4>{title}</h4>
                    <p>{desc}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

footer()