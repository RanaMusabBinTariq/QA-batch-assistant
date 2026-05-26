"""
Deviation & CAPA — investigation + lifecycle in one cohesive page.
"""
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime, date
from utils.ui import (
    setup_page, page_header, footer, teach_box, metric_card,
    status_badge, info_box,
)
from utils.sample_data import get_sample_deviations, get_sample_capas

setup_page("Deviation & CAPA", icon="⚠️")
page_header(
    "Deviation & CAPA",
    "Document deviations, investigate root causes, and track corrective + preventive actions.",
    icon="⚠️",
)

teach_box(
    "<strong>The flow:</strong> A deviation is any time something didn't follow the approved "
    "process or expected result. The deviation gets investigated → root cause identified → "
    "CAPA opened to fix it now AND prevent recurrence. ISO 13485 §8.3 covers deviations; "
    "§8.5.2 / §8.5.3 covers corrective + preventive action."
)

# ============================================================
# TABS — Deviation Generator + CAPA Tracker
# ============================================================
tab1, tab2 = st.tabs(["📝 Generate Deviation", "🔁 CAPA Register"])

# ============================================================
# TAB 1: DEVIATION GENERATOR
# ============================================================
with tab1:
    st.markdown("### Choose a scenario or enter your own")

    scenarios = {
        "pH out of specification": {
            "issue_type": "Out-of-specification", "severity": "Major",
            "description": "Final QC pH measured at 7.6, above specification upper limit of 7.4.",
            "immediate": "Batch placed on QA hold. pH meter recalibrated; result confirmed by second analyst.",
            "root_causes": ["pH meter calibration drift", "Buffer solution preparation error",
                            "Raw material variation", "Sample contamination during analysis"],
        },
        "Fill volume below spec": {
            "issue_type": "Out-of-specification", "severity": "Major",
            "description": "Filling line average volume at 9.7 mL, below 9.8 mL lower specification limit.",
            "immediate": "Filling line stopped. Affected units quarantined. Filling nozzle inspected.",
            "root_causes": ["Filling nozzle wear", "Pump calibration drift",
                            "Bulk solution density variation", "Operator setpoint entry error"],
        },
        "Missing operator signature": {
            "issue_type": "Documentation missing", "severity": "Minor",
            "description": "Operator signature missing on page 4 of batch record (mixing step).",
            "immediate": "Batch held pending signature collection with witness attestation.",
            "root_causes": ["Operator distracted at shift handover",
                            "Batch record design — signature field not prominent",
                            "Workflow does not enforce signing before next step"],
        },
        "Equipment calibration overdue": {
            "issue_type": "Equipment issue", "severity": "Major",
            "description": "Mixing tank temperature probe used past its calibration due date.",
            "immediate": "Probe removed from service. Affected batches identified for impact assessment.",
            "root_causes": ["Calibration schedule not visible to operators",
                            "No interlock to prevent use of overdue equipment",
                            "Calibration team backlog"],
        },
        "Supplier packaging defect": {
            "issue_type": "Supplier issue", "severity": "Minor",
            "description": "Incoming vial lot found to have ~3% out-of-dimension necks.",
            "immediate": "Lot quarantined. Replacement requested. Supplier notified.",
            "root_causes": ["Supplier process drift", "Supplier QC sampling plan inadequate",
                            "Shipping or handling damage"],
        },
    }

    if "scenario" not in st.session_state:
        st.session_state.scenario = None

    scol = st.columns(5)
    for i, name in enumerate(scenarios.keys()):
        with scol[i]:
            if st.button(name, key=f"sc_{i}", use_container_width=True):
                st.session_state.scenario = name

    prefill = scenarios.get(st.session_state.scenario, {})

    st.markdown("### Deviation details")
    c1, c2 = st.columns(2)
    with c1:
        dev_id = st.text_input("Deviation ID", value="DEV-2026-018")
        batch_no = st.text_input("Related Batch", value="BATCH-029")
        issue_type = st.selectbox(
            "Issue Type",
            ["Out-of-specification", "Documentation missing", "Equipment issue",
             "Process issue", "Supplier issue", "Training issue", "Other"],
            index=["Out-of-specification", "Documentation missing", "Equipment issue",
                   "Process issue", "Supplier issue", "Training issue", "Other"].index(
                    prefill.get("issue_type", "Out-of-specification")),
        )
    with c2:
        dev_date = st.date_input("Date of deviation", value=date.today())
        severity = st.selectbox(
            "Severity", ["Minor", "Major", "Critical"],
            index=["Minor", "Major", "Critical"].index(prefill.get("severity", "Minor")),
        )

    description = st.text_area("Issue description", value=prefill.get("description", ""),
                               height=80,
                               placeholder="What happened? Be specific.")
    immediate = st.text_area("Immediate containment action", value=prefill.get("immediate", ""),
                             height=80,
                             placeholder="What was done right away to contain the issue?")

    generate = st.button("📄 Generate deviation summary", type="primary", use_container_width=True)

    if generate and description:
        st.markdown("### Deviation report")
        st.markdown(
            f"""
            <div class="glass-card">
                <div style="display:flex; justify-content:space-between; align-items:center;
                            border-bottom:1px solid rgba(226,232,240,0.6); padding-bottom:12px;
                            margin-bottom:16px;">
                    <div>
                        <div style="font-size:0.78rem; color:#64748B; text-transform:uppercase;
                                    letter-spacing:0.1em; font-weight:600;">Deviation Report</div>
                        <div style="font-family: 'Fraunces', Georgia, serif;
                                    font-size:1.5rem; font-weight:600; color:#0F172A;">{dev_id}</div>
                    </div>
                    <div>{status_badge(severity)}</div>
                </div>
                <div style="display:grid; grid-template-columns:1fr 1fr; gap:12px; margin-bottom:16px;">
                    <div><strong>Batch:</strong> {batch_no}</div>
                    <div><strong>Date:</strong> {dev_date}</div>
                    <div><strong>Issue Type:</strong> {issue_type}</div>
                    <div><strong>Severity:</strong> {severity}</div>
                </div>
                <div style="margin-bottom:14px;">
                    <div style="font-weight:600; color:#0F172A; margin-bottom:4px;">Description</div>
                    <div style="color:#334155;">{description}</div>
                </div>
                <div>
                    <div style="font-weight:600; color:#0F172A; margin-bottom:4px;">
                        Immediate Containment
                    </div>
                    <div style="color:#334155;">{immediate or '— Not yet documented —'}</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Investigation steps
        steps_map = {
            "Out-of-specification": [
                "Confirm result with retest using calibrated equipment",
                "Verify analyst followed test method correctly",
                "Check equipment calibration history",
                "Assess impact on other batches made on same line / day",
            ],
            "Documentation missing": [
                "Search alternative locations (e-batch, paper records)",
                "Interview operators who were on shift",
                "Determine whether activity was performed but not recorded",
            ],
            "Equipment issue": [
                "Quarantine the equipment from service",
                "Identify batches that used equipment since last verification",
                "Plan calibration, repair, or replacement",
            ],
            "Process issue": [
                "Review process parameters against approved limits",
                "Check operator training records",
                "Review SOP for clarity and version use",
            ],
            "Supplier issue": [
                "Quarantine affected supplier lot",
                "Issue supplier non-conformance report",
                "Request supplier corrective action",
                "Review supplier qualification status",
            ],
            "Training issue": [
                "Stop the operator from task until trained",
                "Review training matrix for similar gaps",
                "Schedule training and competency assessment",
            ],
            "Other": [
                "Define scope and impact",
                "Identify affected products and batches",
                "Form an investigation team",
            ],
        }

        st.markdown("#### 🔍 Suggested investigation steps")
        for s in steps_map.get(issue_type, []):
            st.markdown(f"- {s}")

        st.markdown("#### 🎯 Possible root causes")
        rc = prefill.get("root_causes", [
            "Equipment / measurement system", "Method / procedure",
            "Materials / inputs", "Manpower / training",
            "Environment / conditions",
        ])
        info_box(
            "Use <strong>5 Whys</strong> or a <strong>fishbone diagram</strong>. "
            "Don't stop at the first plausible cause — true root cause usually requires asking 'why?' multiple times."
        )
        for r in rc:
            st.markdown(f"- {r}")

        if severity in ("Major", "Critical"):
            st.warning(
                f"**CAPA recommended.** {severity} severity deviations typically warrant a "
                f"Corrective + Preventive Action. Open one referencing **{dev_id}** in the CAPA tab."
            )

# ============================================================
# TAB 2: CAPA REGISTER
# ============================================================
with tab2:
    df = get_sample_capas().copy()
    df["Due Date"] = pd.to_datetime(df["Due Date"]).dt.date
    today = datetime.now().date()
    df["Is Overdue"] = df.apply(
        lambda r: r["Due Date"] < today and r["Status"] != "Closed", axis=1
    )

    total = len(df)
    open_count = (df["Status"] == "Open").sum()
    in_progress = (df["Status"] == "In Progress").sum()
    closed = (df["Status"] == "Closed").sum()
    overdue = df["Is Overdue"].sum()

    c1, c2, c3, c4, c5 = st.columns(5)
    with c1: metric_card("Total", total, variant="info")
    with c2: metric_card("Open", open_count, variant="info")
    with c3: metric_card("In Progress", in_progress, variant="warning")
    with c4: metric_card("Closed", closed, variant="success")
    with c5: metric_card("Overdue", overdue,
                          variant="danger" if overdue > 0 else "success")

    if overdue > 0:
        st.error(
            f"⚠️ **{overdue} CAPA(s) overdue.** Overdue CAPAs are an audit finding "
            "waiting to happen. Close, justify extension formally, or escalate."
        )

    st.markdown("### CAPA register")
    display = df.copy()
    display["Status"] = display.apply(
        lambda r: "🔴 Overdue" if r["Is Overdue"] else r["Status"], axis=1
    )
    cols = ["CAPA ID", "Related Deviation", "Root Cause", "Corrective Action",
            "Preventive Action", "Owner", "Due Date", "Status", "Effectiveness Check"]
    st.dataframe(display[cols], use_container_width=True, hide_index=True, height=280)

    # Charts
    c_a, c_b = st.columns(2)
    with c_a:
        st.markdown("#### Status distribution")
        sc = df["Status"].value_counts().reset_index()
        sc.columns = ["Status", "Count"]
        fig = px.pie(sc, values="Count", names="Status", hole=0.6,
                     color="Status",
                     color_discrete_map={"Open": "#6366F1", "In Progress": "#F59E0B",
                                          "Closed": "#10B981"})
        fig.update_layout(margin=dict(t=10, b=10, l=10, r=10), height=280,
                          paper_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig, use_container_width=True)

    with c_b:
        st.markdown("#### CAPAs by owner")
        oc = df["Owner"].value_counts().reset_index()
        oc.columns = ["Owner", "Count"]
        fig2 = px.bar(oc, x="Owner", y="Count",
                      color_discrete_sequence=["#6366F1"])
        fig2.update_layout(margin=dict(t=10, b=10, l=10, r=10), height=280,
                           xaxis_title=None, paper_bgcolor="rgba(0,0,0,0)",
                           plot_bgcolor="rgba(0,0,0,0)")
        fig2.update_traces(marker_line_width=0)
        st.plotly_chart(fig2, use_container_width=True)

    # Lifecycle
    st.markdown("### 🎓 The 7-stage CAPA lifecycle")
    stages = [
        ("1. Identify", "Where CAPAs come from: deviations, complaints, audit findings, metrics trending."),
        ("2. Investigate root cause", "Use 5 Whys, fishbone, fault tree. Don't stop at the first cause."),
        ("3. Plan corrective action", "Fix the current problem. Owner, deadline, evidence."),
        ("4. Plan preventive action", "Systemic change to stop recurrence. Procedure update, training, interlock."),
        ("5. Execute and document", "Do the work. Keep signed evidence."),
        ("6. Effectiveness check",
         "After implementation, verify the change worked. <strong>The step most often skipped — "
         "and what auditors love to find missing.</strong>"),
        ("7. Close", "Close only when corrective + preventive actions complete AND effectiveness verified."),
    ]
    for s, d in stages:
        with st.expander(s):
            st.markdown(d, unsafe_allow_html=True)

footer()
