"""
QA Quest — gamified MDR / ISO 13485 quiz with three difficulty levels.
"""
import streamlit as st
import random
from utils.ui import (
    setup_page, page_header, footer, teach_box, info_box,
)

setup_page("QA Quest", icon="🎮")
page_header(
    "QA Quest",
    "Test your MDR and ISO 13485 knowledge with scenario-based questions.",
    icon="🎮",
)

teach_box(
    "<strong>How this works:</strong> Pick a difficulty. Each question is a real-world QA scenario. "
    "After each answer, you'll see why it was right or wrong, with the regulatory reference. "
    "Active recall is how this knowledge actually sticks."
)

# ============================================================
# QUESTIONS
# ============================================================
QUESTIONS = {
    "trainee": [
        {"q": "What does CAPA stand for?",
         "options": ["Corrective Action and Process Audit",
                     "Corrective Action and Preventive Action",
                     "Calibration And Process Approval",
                     "Compliance Audit and Performance Action"],
         "correct": 1,
         "why": "Corrective = fix the current problem. Preventive = stop it happening again. ISO 13485 requires both.",
         "ref": "ISO 13485 §8.5.2 and §8.5.3", "category": "Deviation/CAPA"},
        {"q": "An operator notices the pH of a batch is 7.6, but the specification limit is 6.8–7.4. What should they do FIRST?",
         "options": ["Discard the result and re-test until it falls within spec",
                     "Alert QA and document the result; place the batch on hold",
                     "Adjust the batch with acid to bring pH down",
                     "Ignore it — pH measurements drift naturally"],
         "correct": 1,
         "why": "An OOS result must be documented and investigated. Discarding it, adjusting product, or ignoring it are all serious violations.",
         "ref": "ISO 13485 §8.3 — Control of nonconforming product",
         "category": "Deviation/CAPA"},
        {"q": "Where in EU MDR are device classification rules defined?",
         "options": ["Annex I", "Annex II", "Annex VIII", "Annex XIV"],
         "correct": 2,
         "why": "Annex VIII contains the 22 rules used to classify a device as Class I, IIa, IIb, or III.",
         "ref": "EU MDR Annex VIII", "category": "MDR"},
        {"q": "What is an SOP?",
         "options": ["Standard Operating Procedure", "Specified Outcome Protocol",
                     "Site Operations Plan", "Sterilization Operating Process"],
         "correct": 0,
         "why": "Approved written instruction for a controlled task. Personnel must use the current approved version.",
         "ref": "ISO 13485 §4.2.4", "category": "Document Control"},
        {"q": "Which class of medical device has the LOWEST risk?",
         "options": ["Class III", "Class IIb", "Class IIa", "Class I"],
         "correct": 3,
         "why": "Class I is lowest-risk (bandages, wheelchairs). Class III is highest (heart valves, implants).",
         "ref": "EU MDR Annex VIII", "category": "MDR"},
        {"q": "What does CE marking on a medical device mean?",
         "options": ["The device is patented",
                     "The device is approved by the FDA",
                     "The manufacturer declares conformity with applicable EU regulations",
                     "The device is sterile"],
         "correct": 2,
         "why": "Manufacturer's declaration of conformity. For Class IIa+, the notified body's 4-digit number appears next to it.",
         "ref": "EU MDR Article 20", "category": "MDR"},
        {"q": "What is the main purpose of a training matrix?",
         "options": ["Track salary increases",
                     "Show who is trained on what SOPs and identify gaps",
                     "Record vacation days", "Plan team meetings"],
         "correct": 1,
         "why": "Maps roles to required SOPs. Personnel performing controlled tasks must have documented current training.",
         "ref": "ISO 13485 §6.2", "category": "ISO 13485"},
    ],
    "qa_officer": [
        {"q": "A complaint arrives stating a patient experienced temporary blurred vision after device use. They recovered. Two similar complaints exist for the same batch. What is the QA team's first priority?",
         "options": ["Close all three as 'no harm' since the patient recovered",
                     "Assess the trend and reportability per MDR Art. 87/88, start a batch investigation",
                     "Issue a recall immediately",
                     "Wait for more complaints before acting"],
         "correct": 1,
         "why": "Multiple similar complaints on the same batch is a signal. Trend reporting (Art. 88) may apply. Investigation essential because affected product may still be in the field.",
         "ref": "EU MDR Articles 87 and 88", "category": "PMS"},
        {"q": "An auditor asks to see evidence that personnel are competent. What BEST demonstrates this?",
         "options": ["A list of job titles",
                     "Verbal confirmation from the line manager",
                     "Training records mapped to SOPs, with evidence of training delivery and competency assessment",
                     "The Quality Manual"],
         "correct": 2,
         "why": "Documented evidence is what auditors want. ISO 13485 §6.2 requires not just training but evaluation of effectiveness.",
         "ref": "ISO 13485 §6.2", "category": "ISO 13485"},
        {"q": "Within how many days must a serious incident causing death or unanticipated serious deterioration be reported under MDR?",
         "options": ["Immediately and no later than 2 days",
                     "No later than 10 days",
                     "No later than 15 days", "Within 30 days"],
         "correct": 1,
         "why": "MDR Art. 87(3): 2 days for serious public health threats, 10 days for death or unanticipated serious deterioration, 15 days for other serious incidents.",
         "ref": "EU MDR Article 87(3)", "category": "PMS"},
        {"q": "What is the most common CAPA weakness auditors find?",
         "options": ["CAPAs are in the wrong font",
                     "CAPAs are closed without effectiveness verification",
                     "CAPAs reference SOPs", "CAPAs have too many fields"],
         "correct": 1,
         "why": "Closing a CAPA when action is done, without verifying the change actually solved the problem.",
         "ref": "ISO 13485 §8.5.2", "category": "Deviation/CAPA"},
        {"q": "An SOP updated and approved May 1. On May 3, an operator still uses the old version printed at their workstation. This is primarily a failure of:",
         "options": ["Operator training", "Document control",
                     "Calibration", "Internal audit"],
         "correct": 1,
         "why": "Document control failed: the old version was not removed from points of use. §4.2.4 requires obsolete documents are removed or prevented from unintended use.",
         "ref": "ISO 13485 §4.2.4", "category": "Document Control"},
        {"q": "Your supplier of critical glass vials shipped a third defective lot in 90 days. Appropriate QA action?",
         "options": ["Continue accepting — defects happen",
                     "Move to Watchlist or Blocked, initiate supplier non-conformance and CAPA, increase inspection",
                     "Switch suppliers silently",
                     "Lower specifications so lots pass"],
         "correct": 1,
         "why": "Repeated defects = clear signal. Change status, open SNC, request CAPA from supplier, increase incoming inspection until trust rebuilt.",
         "ref": "ISO 13485 §7.4", "category": "ISO 13485"},
        {"q": "The UDI on a device label contains:",
         "options": ["Only the manufacturer's logo",
                     "Two parts: UDI-DI (model) and UDI-PI (production unit)",
                     "Only an internal part number",
                     "The CE mark in barcode form"],
         "correct": 1,
         "why": "DI identifies the model. PI identifies the specific production unit (lot, serial, dates). Enables precise traceability and recall.",
         "ref": "EU MDR Article 27", "category": "MDR"},
        {"q": "Which document defines the EU's General Safety and Performance Requirements for medical devices?",
         "options": ["ISO 13485 Annex A", "EU MDR Annex I",
                     "EU MDR Annex VIII", "ISO 14971 Annex F"],
         "correct": 1,
         "why": "MDR Annex I lists the GSPRs. The manufacturer maintains a GSPR matrix mapping each requirement to evidence.",
         "ref": "EU MDR Annex I", "category": "MDR"},
    ],
    "senior_qa": [
        {"q": "Your notified body schedules an unannounced audit. Two staff out sick. Correct response?",
         "options": ["Refuse until staff return",
                     "Cooperate fully — unannounced audits are an MDR feature; the system must work regardless",
                     "Reschedule at auditor's discretion",
                     "Cancel in writing"],
         "correct": 1,
         "why": "Unannounced audits are explicitly permitted under MDR. The QMS must function every day. Refusing or delaying is a red flag.",
         "ref": "EU MDR + notified body designation", "category": "ISO 13485"},
        {"q": "A Class IIb device sold 3 years has 18 minor performance complaints. None individually serious. What's required?",
         "options": ["Nothing — none are individually serious",
                     "Trend reporting may be required if frequency exceeds baseline; PSUR + risk file must reflect; root cause + CAPA assessment",
                     "Recall the device immediately",
                     "Close all 18 as duplicates"],
         "correct": 1,
         "why": "Statistically significant increases in non-serious incidents must be trend-reported (Art. 88). PSUR (Art. 86) must capture this. Risk file (ISO 14971) updated.",
         "ref": "EU MDR Art. 86, 88; ISO 14971", "category": "PMS"},
        {"q": "Investigator says root cause of an OOS pH result is 'operator error during calibration.' Why might QA push back?",
         "options": ["Operators shouldn't be blamed",
                     "It may be stop-too-early. Why did the process allow an uncalibrated meter to be used? True root cause likely systemic.",
                     "Operator error not allowed under ISO 13485",
                     "QA mustn't interfere with investigations"],
         "correct": 1,
         "why": "Calling 'operator error' a root cause is a common failure. Most operator errors are system errors — missing interlocks, ambiguous SOPs, inadequate verification.",
         "ref": "ISO 13485 §8.5.2", "category": "Deviation/CAPA"},
        {"q": "A field safety corrective action (FSCA) needs action on devices in patient hands. Under MDR, what must accompany it?",
         "options": ["A press release",
                     "A Field Safety Notice (FSN) to users + reporting to Competent Authorities; tracked to closure",
                     "Only an internal email",
                     "Nothing — FSCAs are confidential"],
         "correct": 1,
         "why": "FSCA requires an FSN to affected users plus formal reporting to Competent Authorities and EUDAMED. Tracked to closure per device.",
         "ref": "EU MDR Article 87, MDCG FSCA/FSN guidance", "category": "PMS"},
        {"q": "Why is ISO 14971 critically linked to MDR compliance?",
         "options": ["MDR mandates ISO 14971 by name",
                     "MDR Annex I §3 requires lifecycle risk management; ISO 14971 is the harmonised standard defining how",
                     "It's optional under MDR",
                     "Only required for software devices"],
         "correct": 1,
         "why": "MDR doesn't mandate ISO 14971 by name everywhere but Annex I §3 sets clear risk requirements and ISO 14971 operationalises them. Effectively required.",
         "ref": "EU MDR Annex I §3; ISO 14971", "category": "MDR"},
        {"q": "Auditor finds 4 of 20 sampled batch records have minor signature gaps. Likely classification?",
         "options": ["Observation only",
                     "Minor if isolated; potentially Major if systemic weakness across document control or batch review",
                     "Critical — immediate certificate suspension",
                     "Not a finding"],
         "correct": 1,
         "why": "4 of 20 (20%) suggests systemic issue. Multiple minors in one area can be aggregated into a Major finding.",
         "ref": "Auditor practice; ISO 13485 §4.2.4, §7.5", "category": "Document Control"},
        {"q": "Complaint of suspected device-related infection at a hospital, minimal info provided. Best QA action?",
         "options": ["Close for lack of info",
                     "Document what's known, classify as serious pending investigation, retrieve device, request details, assess reportability conservatively, start Art. 87 clock",
                     "Wait for more complaints",
                     "Issue a recall first, ask later"],
         "correct": 1,
         "why": "Device-related infection is potentially a serious incident — classify conservatively. Art. 87 timeframes begin when manufacturer becomes aware.",
         "ref": "EU MDR Art. 87; ISO 13485 §8.2.2", "category": "PMS"},
    ],
}


def init_state():
    for k, v in [
        ("quest_level", None), ("quest_started", False), ("quest_questions", []),
        ("quest_idx", 0), ("quest_score", 0), ("quest_streak", 0),
        ("quest_max_streak", 0), ("quest_answered", False),
        ("quest_choice", None), ("quest_categories", {}),
    ]:
        if k not in st.session_state:
            st.session_state[k] = v


init_state()


def start_quest(level):
    questions = QUESTIONS[level].copy()
    random.shuffle(questions)
    st.session_state.quest_level = level
    st.session_state.quest_started = True
    st.session_state.quest_questions = questions
    st.session_state.quest_idx = 0
    st.session_state.quest_score = 0
    st.session_state.quest_streak = 0
    st.session_state.quest_max_streak = 0
    st.session_state.quest_answered = False
    st.session_state.quest_choice = None
    st.session_state.quest_categories = {}


def reset_quest():
    for k in ["quest_level", "quest_started", "quest_questions", "quest_idx",
              "quest_score", "quest_streak", "quest_max_streak",
              "quest_answered", "quest_choice", "quest_categories"]:
        if k in st.session_state:
            del st.session_state[k]
    init_state()


# ============================================================
# LEVEL SELECT
# ============================================================
if not st.session_state.quest_started:
    st.markdown(
        """
        <div style="font-family: 'Fraunces', Georgia, serif; font-size: 1.6rem;
                    font-weight: 600; color: #0F172A; margin: 6px 0 16px 0;">
            Choose your difficulty
        </div>
        """,
        unsafe_allow_html=True,
    )

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(
            f"""
            <div class="quest-card">
                <h3>🎓 Trainee</h3>
                <div style="opacity:0.92; font-size:0.95rem; position: relative;">
                    Foundational concepts and definitions. Start here if new to medical-device QA.
                </div>
                <div style="margin-top:14px; font-size:0.85rem; opacity:0.85; position: relative;">
                    {len(QUESTIONS['trainee'])} questions · ~5 minutes
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Start Trainee", key="t", use_container_width=True):
            start_quest("trainee"); st.rerun()

    with c2:
        st.markdown(
            f"""
            <div class="quest-card" style="background: linear-gradient(135deg, #312E81 0%, #6D28D9 50%, #BE185D 100%);">
                <h3>🛡️ QA Officer</h3>
                <div style="opacity:0.92; font-size:0.95rem; position: relative;">
                    Scenario-based decisions you'd face on the job. Applied MDR and ISO 13485.
                </div>
                <div style="margin-top:14px; font-size:0.85rem; opacity:0.85; position: relative;">
                    {len(QUESTIONS['qa_officer'])} questions · ~10 minutes
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Start QA Officer", key="q", use_container_width=True):
            start_quest("qa_officer"); st.rerun()

    with c3:
        st.markdown(
            f"""
            <div class="quest-card" style="background: linear-gradient(135deg, #7F1D1D 0%, #BE123C 50%, #9333EA 100%);">
                <h3>⚡ Senior QA</h3>
                <div style="opacity:0.92; font-size:0.95rem; position: relative;">
                    Complex judgment: audits, FSCAs, trend reporting, root-cause depth.
                </div>
                <div style="margin-top:14px; font-size:0.85rem; opacity:0.85; position: relative;">
                    {len(QUESTIONS['senior_qa'])} questions · ~12 minutes
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Start Senior QA", key="s", use_container_width=True):
            start_quest("senior_qa"); st.rerun()

    info_box(
        "<strong>Recommended:</strong> Read <em>MDR & ISO Academy</em> first. Failing a "
        "question is fine — the explanation is where real learning happens."
    )

else:
    questions = st.session_state.quest_questions
    idx = st.session_state.quest_idx
    total = len(questions)

    if idx >= total:
        # ===== COMPLETED =====
        pct = round(100 * st.session_state.quest_score / total)
        level_label = {"trainee": "Trainee", "qa_officer": "QA Officer",
                        "senior_qa": "Senior QA"}[st.session_state.quest_level]

        if pct >= 90:
            color, msg = "#10B981", "Outstanding — interview-ready on this category."
        elif pct >= 75:
            color, msg = "#6366F1", "Strong performance. Review the ones you missed."
        elif pct >= 50:
            color, msg = "#F59E0B", "Good foundation. Re-read the Academy then retry."
        else:
            color, msg = "#EF4444", "Worth another pass through the Academy."

        st.markdown(
            f"""
            <div style="background: linear-gradient(135deg, #1E1B4B 0%, #4C1D95 45%, #BE185D 100%);
                        border-radius: 22px; padding: 40px 36px; color: white; text-align: center;
                        box-shadow: 0 24px 50px -16px rgba(76, 29, 149, 0.55);">
                <div style="font-size:0.85rem; opacity:0.85; text-transform:uppercase;
                            letter-spacing:0.14em;">{level_label} Quest — Certificate</div>
                <div style="font-family: 'Fraunces', Georgia, serif; font-size:5rem;
                            font-weight:600; margin:14px 0; line-height: 1;">{pct}%</div>
                <div style="font-size:1.35rem; font-weight:600;">
                    {st.session_state.quest_score} / {total} correct
                </div>
                <div style="font-size:1rem; opacity:0.9; margin-top:10px;">
                    Best streak: {st.session_state.quest_max_streak} in a row
                </div>
                <div style="margin-top:22px; padding:14px 22px; background:rgba(255,255,255,0.16);
                            border-radius:12px; display:inline-block;">{msg}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("### Where you scored")
        cats = st.session_state.quest_categories
        if cats:
            for cat, data in cats.items():
                p = round(100 * data["correct"] / data["total"])
                bar = "#10B981" if p >= 75 else ("#F59E0B" if p >= 50 else "#EF4444")
                st.markdown(
                    f"""
                    <div style="margin-bottom:14px;">
                        <div style="display:flex; justify-content:space-between;
                                    font-size:0.95rem; color:#0F172A; margin-bottom:5px;">
                            <strong>{cat}</strong>
                            <span>{data['correct']} / {data['total']} ({p}%)</span>
                        </div>
                        <div style="background:rgba(226,232,240,0.5); border-radius:999px; height:10px;">
                            <div style="background:linear-gradient(90deg, {bar}, {bar}AA);
                                        height:100%; width:{p}%; border-radius:999px;
                                        transition: width 0.6s ease;"></div>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

        c_a, c_b = st.columns(2)
        with c_a:
            if st.button("🔄 Pick different level", use_container_width=True):
                reset_quest(); st.rerun()
        with c_b:
            if st.button(f"🔁 Retry {level_label}", use_container_width=True, type="primary"):
                start_quest(st.session_state.quest_level); st.rerun()
    else:
        # ===== QUESTION IN PROGRESS =====
        q = questions[idx]
        progress = idx / total

        c1, c2, c3, c4 = st.columns(4)
        with c1:
            st.markdown(
                f"<div style='font-size:0.78rem; color:#64748B; text-transform:uppercase; "
                f"letter-spacing:0.08em;'>Question</div>"
                f"<div style='font-family: Fraunces, Georgia, serif; font-size:1.6rem; "
                f"font-weight:600; color:#0F172A;'>{idx+1} / {total}</div>",
                unsafe_allow_html=True,
            )
        with c2:
            st.markdown(
                f"<div style='font-size:0.78rem; color:#64748B; text-transform:uppercase; "
                f"letter-spacing:0.08em;'>Score</div>"
                f"<div style='font-family: Fraunces, Georgia, serif; font-size:1.6rem; "
                f"font-weight:600; color:#10B981;'>{st.session_state.quest_score}</div>",
                unsafe_allow_html=True,
            )
        with c3:
            emoji = "🔥" if st.session_state.quest_streak >= 3 else ""
            st.markdown(
                f"<div style='font-size:0.78rem; color:#64748B; text-transform:uppercase; "
                f"letter-spacing:0.08em;'>Streak</div>"
                f"<div style='font-family: Fraunces, Georgia, serif; font-size:1.6rem; "
                f"font-weight:600; color:#EC4899;'>{st.session_state.quest_streak} {emoji}</div>",
                unsafe_allow_html=True,
            )
        with c4:
            st.markdown(
                f"<div style='font-size:0.78rem; color:#64748B; text-transform:uppercase; "
                f"letter-spacing:0.08em;'>Category</div>"
                f"<div style='font-size:1rem; font-weight:600; color:#6366F1; padding-top:8px;'>"
                f"{q['category']}</div>",
                unsafe_allow_html=True,
            )

        st.markdown(
            f"""
            <div class="xp-bar-container" style="margin-top:18px;">
                <div class="xp-bar-fill" style="width:{progress * 100}%;"></div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(
            f"""
            <div class="glass-card" style="padding: 30px 32px; margin: 24px 0 16px 0;">
                <div style="font-family: 'Fraunces', Georgia, serif; font-size:1.3rem;
                            font-weight:500; color:#0F172A; line-height:1.5;
                            letter-spacing: -0.01em;">
                    {q['q']}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if not st.session_state.quest_answered:
            choice = st.radio(
                "Select your answer:",
                options=list(range(len(q["options"]))),
                format_func=lambda i: q["options"][i],
                key=f"answer_{idx}",
                index=None,
            )
            if st.button("Submit answer", type="primary", use_container_width=True,
                         disabled=(choice is None)):
                st.session_state.quest_choice = choice
                st.session_state.quest_answered = True

                cat = q["category"]
                if cat not in st.session_state.quest_categories:
                    st.session_state.quest_categories[cat] = {"correct": 0, "total": 0}
                st.session_state.quest_categories[cat]["total"] += 1

                if choice == q["correct"]:
                    st.session_state.quest_score += 1
                    st.session_state.quest_streak += 1
                    st.session_state.quest_max_streak = max(
                        st.session_state.quest_max_streak, st.session_state.quest_streak
                    )
                    st.session_state.quest_categories[cat]["correct"] += 1
                else:
                    st.session_state.quest_streak = 0
                st.rerun()
        else:
            choice = st.session_state.quest_choice
            correct = choice == q["correct"]

            if correct:
                st.markdown(
                    f"""
                    <div style="background:linear-gradient(135deg, #D1FAE5, #A7F3D0);
                                border-left:4px solid #10B981; border-radius:14px;
                                padding:22px 26px; margin:14px 0;">
                        <div style="font-family: 'Fraunces', Georgia, serif; font-size:1.4rem;
                                    font-weight:600; color:#065F46;">✓ Correct</div>
                        <div style="margin-top:8px; color:#065F46;">
                            <strong>{q['options'][q['correct']]}</strong>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            else:
                st.markdown(
                    f"""
                    <div style="background:linear-gradient(135deg, #FEE2E2, #FECACA);
                                border-left:4px solid #EF4444; border-radius:14px;
                                padding:22px 26px; margin:14px 0;">
                        <div style="font-family: 'Fraunces', Georgia, serif; font-size:1.4rem;
                                    font-weight:600; color:#991B1B;">✗ Not quite</div>
                        <div style="margin-top:8px; color:#991B1B;">
                            You picked: <em>{q['options'][choice]}</em><br>
                            Correct: <strong>{q['options'][q['correct']]}</strong>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            st.markdown(
                f"""
                <div style="background:linear-gradient(135deg, rgba(240,249,255,0.85),
                                                         rgba(224,242,254,0.6));
                            backdrop-filter: blur(14px);
                            border-left:4px solid #06B6D4; border-radius:14px;
                            padding:20px 24px; margin:14px 0;">
                    <div style="font-weight:700; color:#0C4A6E; margin-bottom:8px;">
                        💡 Why this matters
                    </div>
                    <div style="color:#0C4A6E; line-height:1.7;">{q['why']}</div>
                    <div style="margin-top:12px; font-size:0.85rem; color:#0C4A6E;
                                border-top:1px solid rgba(6,182,212,0.3); padding-top:8px;">
                        📖 {q['ref']}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            if st.button("Next question →", type="primary", use_container_width=True):
                st.session_state.quest_idx += 1
                st.session_state.quest_answered = False
                st.session_state.quest_choice = None
                st.rerun()

        st.markdown("---")
        if st.button("Quit", key="quit_q"):
            reset_quest(); st.rerun()

footer()
