"""
MDR & ISO 13485 Academy — the teaching layer. Written for beginners.
"""
import streamlit as st
from utils.ui import (
    setup_page, page_header, footer, teach_box, info_box,
)

setup_page("MDR & ISO Academy", icon="🎓")
page_header(
    "MDR & ISO 13485 Academy",
    "A plain-English course on EU MDR and ISO 13485 — written for absolute beginners.",
    icon="🎓",
)

teach_box(
    "<strong>How to use this page.</strong> Read top to bottom, or jump to a section. "
    "Every term is defined the first time it appears. Every regulation reference comes with "
    "a plain-English explanation. When you're done, head to <strong>QA Quest</strong> to test "
    "what stuck."
)

# ============================================================
# TOC
# ============================================================
st.markdown(
    """
    <div style="font-family: 'Fraunces', Georgia, serif; font-size: 1.6rem;
                font-weight: 600; color: #0F172A; margin: 6px 0 12px 0;
                letter-spacing: -0.02em;">
        Course outline
    </div>
    """,
    unsafe_allow_html=True,
)
st.markdown(
    """
    1. **Why medical-device regulation exists** — the patient-safety story
    2. **What is a medical device?** — definition, examples, what's not a device
    3. **Device classes I, IIa, IIb, III** — the risk-based system
    4. **The two pillars: ISO 13485 + EU MDR** — what each is and how they fit together
    5. **ISO 13485 walkthrough** — every clause (4–8) in plain English
    6. **EU MDR walkthrough** — the articles and annexes that matter most
    7. **ISO 14971 — risk management** — the bonus standard QA must know
    8. **Vocabulary cheat sheet** — terms you'll hear every day
    """
)

# ============================================================
# 1. WHY
# ============================================================
st.markdown("---")
st.markdown("## 1. Why medical-device regulation exists")
st.markdown(
    """
    A medical device can be anything from a thermometer to a pacemaker. People use them when
    they're sick, injured, or vulnerable. If a device fails, a person can be harmed or die.

    Regulators ask one question over and over: **"How do you know your product is safe and works?"**

    Their job is to make sure that *before* a device is sold in their market, the manufacturer has:
    - Proven the device does what it claims
    - Identified everything that could go wrong
    - Reduced those risks as far as reasonably possible
    - Set up systems to catch problems if they happen anyway
    - Committed to monitor the device after launch

    Two main tools enforce this in the EU: **ISO 13485** (the quality system standard) and the
    **EU Medical Device Regulation (MDR)** (the law).
    """
)

# ============================================================
# 2. WHAT IS A DEVICE
# ============================================================
st.markdown("---")
st.markdown("## 2. What is a medical device?")
teach_box(
    "<strong>MDR Article 2(1):</strong> a medical device is any instrument, apparatus, "
    "appliance, software, implant, reagent, material, or other article intended by the "
    "manufacturer to be used for human beings for medical purposes — diagnosis, prevention, "
    "monitoring, prediction, prognosis, treatment, or alleviation of disease, injury, or disability. "
    "The principal action is <em>not</em> achieved by pharmacological, immunological, or metabolic "
    "means (those would be medicines, not devices)."
)
st.markdown(
    """
    The simpler version: **if it's used on or for a patient for a medical reason, and it works
    mainly through physical/mechanical/electronic action (not chemistry inside the body), it's
    probably a device.**

    Examples that ARE medical devices: surgical scalpels, wheelchairs, contact lenses, software
    that calculates insulin dosing, eye-drop applicators (the bottle + dropper system),
    pregnancy tests, pacemakers.

    Examples that are NOT: medicines, cosmetics, general wellness apps that don't make medical
    claims, non-medical PPE.

    **Key insight:** the manufacturer's **intended purpose** decides what something is. The same
    physical object can be a device, a cosmetic, or a consumer product depending on what you claim it does.
    """
)
info_box(
    "<strong>For this app:</strong> we simulate an ophthalmic liquid medical device — something "
    "like a sterile irrigation solution used in eye surgery, or a viscoelastic substance protecting "
    "the cornea. These are physical products applied to the eye, regulated as medical devices."
)

# ============================================================
# 3. CLASSES
# ============================================================
st.markdown("---")
st.markdown("## 3. Device classes — the risk-based system")
st.markdown(
    """
    Not every device gets the same scrutiny. The EU sorts devices into four classes:

    | Class | Risk | Examples | Oversight |
    |---|---|---|---|
    | **I** | Lowest | Reusable surgical instruments, bandages, wheelchairs | Self-declared by manufacturer (most cases) |
    | **IIa** | Low–medium | Contact lenses, hearing aids, ultrasound probes | Notified body involvement |
    | **IIb** | Medium–high | Ventilators, infusion pumps, defibrillators | Stricter notified body involvement |
    | **III** | Highest | Heart valves, breast implants, neural stents | Heaviest notified body involvement, more clinical evidence |

    Classification follows **MDR Annex VIII** rules and considers duration of contact, body location,
    active vs non-active, and what the device does.
    """
)
teach_box(
    "<strong>Who is a 'notified body'?</strong> An independent organisation (e.g. BSI Netherlands, "
    "TÜV SÜD, Dekra) designated by EU Member States to assess manufacturers against MDR requirements. "
    "For Class IIa+ devices, the notified body audits the QMS and reviews technical documentation "
    "before the device can carry the CE mark."
)

# ============================================================
# 4. TWO PILLARS
# ============================================================
st.markdown("---")
st.markdown("## 4. The two pillars: ISO 13485 + EU MDR")
st.markdown(
    """
    - **ISO 13485** = the *quality management system* standard. International, written by ISO.
      Voluntary in principle, required in practice.
    - **EU MDR (Regulation 2017/745)** = EU law. Mandatory if you sell in the EU.

    ISO 13485 tells you *how* to organise your company. MDR tells you *what regulators expect*
    when they look at your company. **A modern QMS satisfies both at once.**
    """
)
c1, c2 = st.columns(2)
with c1:
    st.markdown(
        """
        #### 📘 ISO 13485
        - International standard
        - Focus: quality management system
        - Structure: clauses 1–8
        - Current version: 2016
        - Certifies the **system**
        """
    )
with c2:
    st.markdown(
        """
        #### 📕 EU MDR
        - EU law (Regulation 2017/745)
        - Focus: market access + post-market
        - Structure: articles + annexes
        - In force since: 26 May 2021
        - Regulates **products and manufacturers**
        """
    )

# ============================================================
# 5. ISO 13485
# ============================================================
st.markdown("---")
st.markdown("## 5. ISO 13485 walkthrough")

st.markdown("ISO 13485 has 8 clauses. The real meat is 4–8.")

with st.expander("Clause 4 — Quality Management System (general)"):
    st.markdown(
        """
        **Plain English:** your company must have a written QMS. Documented procedures, defined
        responsibilities, controlled records.

        **Sub-clauses to know:**
        - §4.2.4 Control of documents — people must use the *current approved* version
        - §4.2.5 Control of records — records must be retrievable and protected

        **Where this shows up in the app:** QMS Documents page.
        """
    )
with st.expander("Clause 5 — Management Responsibility"):
    st.markdown(
        """
        **Plain English:** top management owns the QMS. They must do management reviews, provide
        resources, appoint a management representative.

        **Without leadership buy-in, the QMS rots.** Auditors check that management reviews
        actually happen — with inputs (complaints, findings, CAPAs) and outputs (decisions, resources).
        """
    )
with st.expander("Clause 6 — Resource Management"):
    st.markdown(
        """
        **Plain English:** right people, right infrastructure, right work environment.
        §6.2 (training) is the one QA touches daily.
        """
    )
with st.expander("Clause 7 — Product Realization (the big one)"):
    st.markdown(
        """
        Covers everything about *making* the product: planning, design controls (§7.3), purchasing/suppliers
        (§7.4), production (§7.5), traceability/UDI (§7.5.8), and calibration (§7.6). Most quality
        issues are born in clause 7.

        **In the app:** Batch Release, Supplier section, Label/IFU.
        """
    )
with st.expander("Clause 8 — Measurement, Analysis, Improvement (the QA core)"):
    st.markdown(
        """
        **The QA Officer's daily clause.**
        - §8.2.2 Complaint handling
        - §8.2.3 Reporting to regulatory authorities
        - §8.2.4 Internal audit
        - §8.3 Control of nonconforming product (deviations)
        - §8.4 Analysis of data (trending)
        - §8.5 Improvement (CAPA)

        **In the app:** Deviation & CAPA, Complaints, Audit & Metrics.
        """
    )

# ============================================================
# 6. EU MDR
# ============================================================
st.markdown("---")
st.markdown("## 6. EU MDR walkthrough")

st.markdown("### Key articles")

with st.expander("Article 10 — General obligations of the manufacturer"):
    st.markdown(
        """
        Manufacturer is responsible for everything: design, manufacturing, QMS, risk management,
        technical documentation, clinical evaluation, post-market surveillance, registration, and reporting.

        **§10(9) specifically requires a QMS** — that's why ISO 13485 exists; it's the practical way to meet 10(9).
        """
    )
with st.expander("Article 15 — Person Responsible for Regulatory Compliance (PRRC)"):
    st.markdown(
        """
        Every manufacturer must have at least one PRRC — a qualified person ensuring regulatory compliance.
        QA Officers work closely with PRRC; sometimes the QA is the PRRC.
        """
    )
with st.expander("Article 20 — CE marking"):
    st.markdown(
        """
        CE on a device = the manufacturer declares conformity with applicable EU requirements.
        For Class IIa+ the notified body's 4-digit number appears next to the CE mark.
        """
    )
with st.expander("Article 27 — Unique Device Identification (UDI)"):
    st.markdown(
        """
        Every device must carry a UDI: machine-readable code with two parts.
        - **UDI-DI** identifies the model
        - **UDI-PI** identifies the production unit (lot, serial, expiry, mfg date)

        UDIs feed into **EUDAMED** for traceability and recall.
        """
    )
with st.expander("Article 61 — Clinical evaluation"):
    st.markdown(
        """
        Manufacturer must produce a Clinical Evaluation Report (CER) — evidence benefits outweigh
        risks based on clinical data. Updated continuously.
        """
    )
with st.expander("Article 83 — Post-Market Surveillance"):
    st.markdown(
        """
        Manufacturers must have an active, planned PMS system. Inputs: complaints, returns, literature,
        vigilance, user feedback. PMS plan and report are required documents.
        """
    )
with st.expander("Article 86 — Periodic Safety Update Report (PSUR)"):
    st.markdown(
        """
        Higher classes prepare PSURs at intervals:
        - Class IIa: every 2 years
        - Class IIb and III: annually
        - Implantable + Class III: submitted to authorities annually
        """
    )
with st.expander("Article 87 — Reporting of serious incidents (vigilance)"):
    st.markdown(
        """
        Reporting timeframes:
        - **2 days** for serious public-health threat
        - **10 days** for death or unanticipated serious deterioration in health
        - **15 days** for other serious incidents

        **One of the highest-stakes articles in the MDR.**
        """
    )
with st.expander("Article 88 — Trend reporting"):
    st.markdown(
        """
        If statistically significant increases in non-serious incidents occur, they must be
        trend-reported — even if no individual incident is reportable.
        """
    )

st.markdown("### Key annexes")
with st.expander("Annex I — General Safety and Performance Requirements (GSPRs)"):
    st.markdown(
        """
        **The most important annex.** Lists every requirement a device must meet. The manufacturer
        maintains a **GSPR matrix** mapping each requirement to evidence. The notified body reviews this.
        """
    )
with st.expander("Annex II & III — Technical Documentation"):
    st.markdown(
        """
        - Annex II — technical documentation describing the device
        - Annex III — technical documentation on post-market surveillance
        """
    )
with st.expander("Annex VIII — Classification rules"):
    st.markdown(
        """
        22 rules determining Class I / IIa / IIb / III. Wrong classification = wrong regulatory path =
        potentially illegal product.
        """
    )

# ============================================================
# 7. ISO 14971
# ============================================================
st.markdown("---")
st.markdown("## 7. Bonus: ISO 14971 — Risk Management")
teach_box(
    "Every QA Officer in medical devices must know ISO 14971. Both ISO 13485 (§7.1) and MDR "
    "(Annex I §3) require risk management, and ISO 14971 is the harmonised standard that defines how."
)
st.markdown(
    """
    The structured process:
    1. **Risk analysis** — identify hazards
    2. **Risk evaluation** — probability × severity
    3. **Risk control** — design, protection, information
    4. **Residual risk** — is what remains acceptable?
    5. **Overall residual risk** — total picture
    6. **Risk management report** — kept current through device life
    7. **Production + post-production info** — real-world data feeds back

    The **risk management file** is one of the most-audited documents.
    """
)

# ============================================================
# 8. VOCABULARY
# ============================================================
st.markdown("---")
st.markdown("## 8. Vocabulary cheat sheet")

vocab = [
    ("QMS", "Quality Management System"),
    ("SOP", "Standard Operating Procedure"),
    ("Batch / Lot", "A defined quantity made under the same conditions"),
    ("Specification", "Allowed range of a measurable quality attribute"),
    ("OOS", "Out Of Specification"),
    ("Deviation", "Anything that didn't follow the approved process"),
    ("CAPA", "Corrective Action + Preventive Action"),
    ("Root cause", "Fundamental reason something went wrong"),
    ("5 Whys", "Root cause technique — ask why five times"),
    ("Validation", "Documented evidence a process consistently produces expected output"),
    ("Calibration", "Confirming an instrument reads correctly against a known standard"),
    ("GMP", "Good Manufacturing Practice"),
    ("PMS", "Post-Market Surveillance"),
    ("Vigilance", "Subset of PMS for serious incidents reported to regulators"),
    ("PSUR", "Periodic Safety Update Report"),
    ("FSCA", "Field Safety Corrective Action"),
    ("FSN", "Field Safety Notice — communication accompanying an FSCA"),
    ("UDI", "Unique Device Identifier"),
    ("Notified Body", "Independent organisation that audits and certifies manufacturers"),
    ("Competent Authority", "National regulatory authority in each EU Member State"),
    ("EUDAMED", "European Database on Medical Devices"),
    ("PRRC", "Person Responsible for Regulatory Compliance"),
    ("CER", "Clinical Evaluation Report"),
    ("GSPR", "General Safety and Performance Requirements (MDR Annex I)"),
    ("Risk file", "Output of the ISO 14971 risk management process"),
    ("CE mark", "Marking declaring conformity with EU regulations"),
]

for i in range(0, len(vocab), 2):
    cols = st.columns(2)
    for j, col in enumerate(cols):
        if i + j < len(vocab):
            term, definition = vocab[i + j]
            with col:
                st.markdown(
                    f"""
                    <div style="background:rgba(255,255,255,0.7); backdrop-filter: blur(14px);
                                border:1px solid rgba(226,232,240,0.6); border-radius:12px;
                                padding:14px 18px; margin-bottom:10px;
                                transition: all 0.25s ease;">
                        <div style="font-weight:700; color:#0F172A;">{term}</div>
                        <div style="font-size:0.88rem; color:#475569; margin-top:2px;">{definition}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

st.markdown("---")
info_box(
    "<strong>Ready to test what you learned?</strong> Head to <strong>QA Quest</strong> "
    "for scenario-based questions with explanations."
)

footer()
