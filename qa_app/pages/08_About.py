"""
About — background, tech, disclaimer. Short, factual, no pitch.
"""
import streamlit as st
from utils.ui import (
    setup_page, page_header, footer, info_box, disclaimer_box,
    AUTHOR_NAME, AUTHOR_CREDENTIALS, AUTHOR_LINKEDIN, AUTHOR_GITHUB,
)

setup_page("About", icon="ℹ️")
page_header(
    "About",
    "Background, technology, and disclaimer.",
    icon="ℹ️",
)

# ===== ABOUT =====
st.markdown(
    f"""
    <div style="font-family: 'Fraunces', Georgia, serif; font-size: 1.5rem;
                font-weight: 600; color: #0F172A; margin: 6px 0 12px 0;">
        About me
    </div>
    <div style="color: #334155; font-size: 1.02rem; line-height: 1.75;">
        I'm <strong>{AUTHOR_NAME}</strong>, {AUTHOR_CREDENTIALS}, based in Pfarrkirchen, Germany.
        My background spans pharmacies, pharmaceutical manufacturing, and health insurance operations.
        I'm currently pursuing an MSc in Digital Health at Deggendorf Institute of Technology.
        <br><br>
        I built this app to learn EU MDR and ISO 13485 through practice, inspired by Medical
        Device QA Officer roles I'm exploring.
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    f"""
    <div style="margin-top: 24px;">
        <a href="{AUTHOR_LINKEDIN}" target="_blank"
           style="display: inline-block; padding: 12px 22px;
                  background: linear-gradient(135deg, #6366F1, #8B5CF6, #EC4899);
                  background-size: 200% 200%;
                  color: white; border-radius: 12px; text-decoration: none;
                  font-weight: 600; margin-right: 10px;
                  box-shadow: 0 6px 16px -3px rgba(99, 102, 241, 0.4);
                  transition: all 0.3s ease;">
            💼 LinkedIn ↗
        </a>
        <a href="{AUTHOR_GITHUB}" target="_blank"
           style="display: inline-block; padding: 12px 22px;
                  background: rgba(255,255,255,0.75); backdrop-filter: blur(14px);
                  border: 1px solid rgba(226,232,240,0.8);
                  color: #0F172A; border-radius: 12px; text-decoration: none;
                  font-weight: 600; margin-right: 10px;
                  transition: all 0.3s ease;">
            💻 GitHub ↗
        </a>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("<div style='height: 36px;'></div>", unsafe_allow_html=True)

# ===== STACK =====
st.markdown(
    """
    <div style="font-family: 'Fraunces', Georgia, serif; font-size: 1.5rem;
                font-weight: 600; color: #0F172A; margin: 6px 0 12px 0;">
        Technology
    </div>
    """,
    unsafe_allow_html=True,
)
st.markdown(
    """
    Python · Streamlit (multi-page) · pandas · Plotly · custom CSS.
    No database — all data is in-memory and fictional.
    Deployable on Streamlit Community Cloud free tier.
    """
)

st.markdown("<div style='height: 36px;'></div>", unsafe_allow_html=True)

# ===== DISCLAIMER =====
st.markdown(
    """
    <div style="font-family: 'Fraunces', Georgia, serif; font-size: 1.5rem;
                font-weight: 600; color: #0F172A; margin: 6px 0 12px 0;">
        Disclaimer
    </div>
    """,
    unsafe_allow_html=True,
)
disclaimer_box(
    "<strong>Simulated educational portfolio project.</strong><br><br>"
    "Not a validated Quality Management System, not a medical device, not medical/legal/regulatory "
    "advice. Must not be used for real product release, batch disposition, complaint reporting, "
    "vigilance reporting, supplier qualification, training records, or any other regulated activity.<br><br>"
    "<strong>All data is fictional.</strong> Product names, batch numbers, supplier names, "
    "complaints, deviations, CAPAs, employees, and metrics are invented.<br><br>"
    "<strong>No affiliation.</strong> Not associated with any medical-device manufacturer, "
    "distributor, notified body, competent authority, or regulator. References to EU MDR, "
    "ISO 13485, ISO 14971, and other standards are for educational purposes — they are not "
    "authoritative interpretations.<br><br>"
    "Real medical-device QA decisions must be made by qualified personnel using approved procedures, "
    "validated systems, and current regulatory text."
)

footer()