"""
Batch Release Workflow — the core QA decision engine.
Merges specification checking + documentation review + deviation flag → release verdict.
"""
import streamlit as st
import re
from datetime import date
from utils.ui import (
    setup_page, page_header, footer, decision_card,
    status_badge, teach_box, info_box, metric_card,
)
from utils.sample_data import SPECS

setup_page("Batch Release", icon="🏭")
page_header(
    "Batch Release Workflow",
    "Enter batch data → get a simulated QA release decision with full reasoning.",
    icon="🏭",
)

teach_box(
    "<strong>What this page does:</strong> A QA Officer reviews each batch before release. "
    "They check that test results meet specifications, that documentation is complete, and "
    "that any deviations have been resolved. This page simulates that decision end to end."
)

# ============================================================
# INPUTS
# ============================================================
st.markdown("### 📥 Batch information")

with st.form("batch_form"):
    c1, c2, c3 = st.columns(3)
    with c1:
        batch_number = st.text_input("Batch Number", value="BATCH-029")
    with c2:
        product_name = st.selectbox(
            "Product",
            ["VitreoClear 10mL", "RetinaPure 5mL", "OcuBalance 15mL"]
        )
    with c3:
        mfg_date = st.date_input("Manufacturing Date", value=date.today())

    st.markdown("#### 🧪 Test results")
    st.caption(
        f"Specs: pH {SPECS['pH']['min']}–{SPECS['pH']['max']} · "
        f"Fill {SPECS['Fill Volume']['min']}–{SPECS['Fill Volume']['max']} mL · "
        f"Mixing {SPECS['Mixing Time']['min']}–{SPECS['Mixing Time']['max']} min · "
        f"Temp {SPECS['Temperature']['min']}–{SPECS['Temperature']['max']} °C"
    )
    t1, t2, t3, t4 = st.columns(4)
    with t1:
        ph = st.number_input("pH", 0.0, 14.0, 7.1, 0.1)
    with t2:
        fill = st.number_input("Fill Volume (mL)", 0.0, 50.0, 10.0, 0.1)
    with t3:
        mixing = st.number_input("Mixing Time (min)", 0, 120, 32, 1)
    with t4:
        temp = st.number_input("Process Temp (°C)", 0.0, 50.0, 22.5, 0.1)

    st.markdown("#### 📋 Documentation")
    d1, d2, d3 = st.columns(3)
    with d1:
        qc_attached = st.checkbox("QC results attached", value=True)
        batch_record = st.checkbox("Batch record complete", value=True)
    with d2:
        operator_sigs = st.checkbox("Operator signatures complete", value=True)
        rm_lots = st.checkbox("Raw material lot numbers recorded", value=True)
    with d3:
        cleaning = st.checkbox("Cleaning record available", value=True)
        open_deviation = st.checkbox("Open deviation exists", value=False)

    submitted = st.form_submit_button("🔍 Run QA Review", use_container_width=True, type="primary")


# ============================================================
# DECISION LOGIC
# ============================================================
def evaluate(ph, fill, mixing, temp, qc, br, sigs, rm, cl, dev):
    results = []
    oos = []

    def check(name, value):
        s = SPECS[name]
        ok = s["min"] <= value <= s["max"]
        results.append({
            "Test": s["name"],
            "Specification": f"{s['min']} – {s['max']} {s['unit']}".strip(),
            "Result": f"{value} {s['unit']}".strip(),
            "Status": "Pass" if ok else "Fail",
        })
        if not ok:
            oos.append(name)

    check("pH", ph); check("Fill Volume", fill)
    check("Mixing Time", mixing); check("Temperature", temp)

    doc_checks = {
        "QC results attached": qc, "Batch record complete": br,
        "Operator signatures complete": sigs, "Raw material lot numbers recorded": rm,
        "Cleaning record available": cl,
    }
    missing = [k for k, v in doc_checks.items() if not v]

    if oos:
        verdict, variant = "Hold", "hold"
        reason = (
            f"Batch <strong>{batch_number}</strong> is on <strong>HOLD</strong> — out of "
            f"specification: <strong>{', '.join(oos)}</strong>. Open a deviation, verify "
            f"equipment calibration, and route to QA for investigation."
        )
    elif missing:
        verdict, variant = "Hold", "hold"
        reason = (
            f"Batch <strong>{batch_number}</strong> is on <strong>HOLD</strong> — missing "
            f"documentation: <strong>{', '.join(missing)}</strong>."
        )
    elif dev:
        verdict, variant = "Needs QA Review", "review"
        reason = (
            f"Test results and documentation in order, but an <strong>open deviation</strong> "
            f"is associated with batch {batch_number}. QA must assess deviation impact on release."
        )
    else:
        verdict, variant = "Approved for QA Release", "approved"
        reason = (
            f"All tests within specification, documentation complete, no open deviations for "
            f"batch {batch_number}. Recommended: <strong>release</strong> following standard QA sign-off."
        )

    return {"verdict": verdict, "variant": variant, "reason": reason,
            "results": results, "missing": missing, "oos": oos}


if submitted:
    outcome = evaluate(ph, fill, mixing, temp, qc_attached, batch_record,
                       operator_sigs, rm_lots, cleaning, open_deviation)

    # Decision card
    decision_card(outcome["verdict"], outcome["reason"], outcome["variant"])

    # Summary metrics row
    m1, m2, m3, m4 = st.columns(4)
    passes = sum(1 for r in outcome["results"] if r["Status"] == "Pass")
    docs_ok = 5 - len(outcome["missing"])
    with m1: metric_card("Tests Passing", f"{passes}/4",
                          variant="success" if passes == 4 else "danger")
    with m2: metric_card("Docs Complete", f"{docs_ok}/5",
                          variant="success" if docs_ok == 5 else "warning")
    with m3: metric_card("Open Deviations", "1" if open_deviation else "0",
                          variant="warning" if open_deviation else "success")
    with m4: metric_card("OOS Items", len(outcome["oos"]),
                          variant="danger" if outcome["oos"] else "success")

    st.markdown("<div style='height: 16px;'></div>", unsafe_allow_html=True)

    # Two-column detail
    col_left, col_right = st.columns(2)

    with col_left:
        st.markdown("#### Specification check")
        for r in outcome["results"]:
            st.markdown(
                f"""
                <div style="background:rgba(255,255,255,0.7); backdrop-filter: blur(14px);
                            border:1px solid rgba(226,232,240,0.6); border-radius:14px;
                            padding:14px 18px; margin-bottom:10px; display:flex;
                            justify-content:space-between; align-items:center;
                            transition: all 0.25s ease;">
                    <div>
                        <div style="font-weight:600; color:#0F172A; font-size:0.98rem;">{r['Test']}</div>
                        <div style="font-size:0.85rem; color:#64748B;">
                            Spec: {r['Specification']} · Result: <strong>{r['Result']}</strong>
                        </div>
                    </div>
                    <div>{status_badge(r['Status'])}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    with col_right:
        st.markdown("#### Documentation status")
        all_docs = [
            ("QC results attached", qc_attached),
            ("Batch record complete", batch_record),
            ("Operator signatures complete", operator_sigs),
            ("Raw material lot numbers recorded", rm_lots),
            ("Cleaning record available", cleaning),
            ("Open deviation", not open_deviation),
        ]
        for name, ok in all_docs:
            icon = "✓" if ok else "✗"
            color = "#10B981" if ok else "#EF4444"
            bg = "rgba(16,185,129,0.08)" if ok else "rgba(239,68,68,0.08)"
            label = name if name != "Open deviation" else (
                "No open deviation" if ok else "Open deviation present"
            )
            st.markdown(
                f"""
                <div style="background:rgba(255,255,255,0.7); backdrop-filter: blur(14px);
                            border:1px solid rgba(226,232,240,0.6); border-radius:14px;
                            padding:14px 18px; margin-bottom:10px; display:flex;
                            align-items:center; gap:12px;">
                    <div style="width:28px; height:28px; border-radius:50%;
                                background:{bg}; color:{color}; display:flex;
                                align-items:center; justify-content:center;
                                font-weight:700;">{icon}</div>
                    <div style="color:#0F172A; font-size:0.95rem;">{label}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # Suggested actions
    st.markdown("#### Suggested next actions")
    actions = []
    if outcome["oos"]:
        actions += [
            "Place batch on quality hold and lock from release",
            "Open a formal deviation report (Deviation & CAPA page)",
            "Verify equipment calibration logs for the failed test(s)",
            "Route to QA for root-cause investigation",
        ]
    if outcome["missing"]:
        actions.append("Complete or retrieve missing documentation")
    if open_deviation and not outcome["oos"] and not outcome["missing"]:
        actions += ["Assess deviation impact on release", "Document deviation closure status"]
    if not actions:
        actions = [
            "Route for QA reviewer signature per SOP-001",
            "Update batch release register",
            "Archive batch record per retention policy",
        ]
    for i, a in enumerate(actions, 1):
        st.markdown(f"**{i}.** {a}")

    # Download summary
    summary = f"""BATCH RELEASE ASSESSMENT — SIMULATED
=====================================
Batch:    {batch_number}
Product:  {product_name}
Date:     {mfg_date}
Decision: {outcome['verdict']}

TEST RESULTS
------------
"""
    for r in outcome["results"]:
        summary += f"  {r['Test']}: {r['Result']}  (Spec {r['Specification']}) → {r['Status']}\n"
    summary += "\nDOCUMENTATION\n-------------\n"
    for name, ok in [
        ("QC results attached", qc_attached), ("Batch record complete", batch_record),
        ("Operator signatures complete", operator_sigs),
        ("Raw material lot numbers recorded", rm_lots),
        ("Cleaning record available", cleaning),
    ]:
        summary += f"  [{'X' if ok else ' '}] {name}\n"
    summary += f"  Open deviation: {'Yes' if open_deviation else 'No'}\n\n"
    summary += "RATIONALE\n---------\n" + re.sub(r"<[^>]+>", "", outcome["reason"])
    summary += "\n\nDISCLAIMER: Simulated educational output. Not for real product release."

    st.download_button("⬇ Download decision summary", data=summary,
                       file_name=f"qa_decision_{batch_number}.txt", mime="text/plain")
else:
    info_box(
        "Fill in the batch information above and click <strong>Run QA Review</strong> "
        "to see a simulated QA release decision."
    )

# Try scenarios
st.markdown("---")
st.markdown(
    """
    <div style="font-family: 'Fraunces', Georgia, serif; font-size: 1.3rem;
                font-weight: 600; color: #0F172A; margin-bottom: 14px;">
        Try these scenarios
    </div>
    """,
    unsafe_allow_html=True,
)
e1, e2, e3 = st.columns(3)
with e1:
    st.markdown("""
    <div class="feature-card">
        <div class="icon">✅</div>
        <h4>Clean batch</h4>
        <p>Defaults as shown — should result in <strong>Approved for QA Release</strong>.</p>
    </div>""", unsafe_allow_html=True)
with e2:
    st.markdown("""
    <div class="feature-card">
        <div class="icon">🛑</div>
        <h4>OOS pH</h4>
        <p>Set pH = 7.6 → should produce <strong>Hold</strong> with specific reasoning.</p>
    </div>""", unsafe_allow_html=True)
with e3:
    st.markdown("""
    <div class="feature-card">
        <div class="icon">⚠️</div>
        <h4>Open deviation</h4>
        <p>Tick "Open deviation exists" with passing tests → <strong>Needs QA Review</strong>.</p>
    </div>""", unsafe_allow_html=True)

footer()
