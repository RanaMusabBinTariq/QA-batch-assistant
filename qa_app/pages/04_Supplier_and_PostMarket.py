"""
Supplier & Post-Market — supplier quality + complaint/PMS + label/IFU.
The "external view" of the QMS: who sends us materials, who's using our product, what the label says.
"""
import streamlit as st
import pandas as pd
import plotly.express as px
from utils.ui import (
    setup_page, page_header, footer, teach_box, metric_card,
    status_badge, info_box,
)
from utils.sample_data import (
    get_sample_suppliers, get_sample_complaints,
)

setup_page("Supplier & Post-Market", icon="🌍")
page_header(
    "Supplier & Post-Market",
    "Supplier quality, complaints and vigilance, and EU labelling — the outward-facing QMS.",
    icon="🌍",
)

teach_box(
    "<strong>What's covered here:</strong> Suppliers feed your manufacturing (ISO 13485 §7.4). "
    "Complaints feed your post-market surveillance (MDR Art. 83–88). Labels and IFUs are how "
    "the device reaches users in each market (MDR Annex I §23). These three connect — a label "
    "complaint may trace back to a supplier, and post-market data must feed your risk file."
)

tab1, tab2, tab3 = st.tabs(["🏢 Suppliers", "📨 Complaints / PMS", "🏷️ Label & IFU"])

# ============================================================
# TAB 1: SUPPLIERS
# ============================================================
with tab1:
    df = get_sample_suppliers().copy()
    approved = (df["Status"] == "Approved").sum()
    watchlist = (df["Status"] == "Watchlist").sum()
    blocked = (df["Status"] == "Blocked").sum()
    total_defects = df["Defects (last 90d)"].sum()
    avg_otd = round(df["On-Time %"].mean(), 1)

    c1, c2, c3, c4, c5 = st.columns(5)
    with c1: metric_card("Approved", approved, variant="success")
    with c2: metric_card("Watchlist", watchlist, variant="warning")
    with c3: metric_card("Blocked", blocked,
                          variant="danger" if blocked > 0 else "success")
    with c4: metric_card("Defects 90d", total_defects,
                          variant="warning" if total_defects > 10 else "info")
    with c5: metric_card("Avg On-Time", f"{avg_otd}%", variant="info")

    if blocked > 0:
        st.error(
            f"🛑 **{blocked} blocked supplier(s).** Material from blocked suppliers "
            "must not be used. Requalification required before reinstatement."
        )

    st.markdown("### Supplier register")
    cols = ["Supplier", "Item", "Approved", "Defects (last 90d)", "On-Time %", "Last Review", "Status"]
    st.dataframe(df[cols], use_container_width=True, hide_index=True)

    c_a, c_b = st.columns(2)
    with c_a:
        st.markdown("#### Defects by supplier")
        fig = px.bar(df.sort_values("Defects (last 90d)", ascending=False),
                     x="Supplier", y="Defects (last 90d)", color="Status",
                     color_discrete_map={"Approved": "#10B981", "Watchlist": "#F59E0B",
                                          "Blocked": "#EF4444"})
        fig.update_layout(margin=dict(t=10, b=10, l=10, r=10), height=300,
                          xaxis_title=None, paper_bgcolor="rgba(0,0,0,0)",
                          plot_bgcolor="rgba(0,0,0,0)",
                          legend=dict(orientation="h", y=-0.4))
        fig.update_traces(marker_line_width=0)
        fig.update_xaxes(tickangle=-30)
        st.plotly_chart(fig, use_container_width=True)

    with c_b:
        st.markdown("#### On-time delivery")
        fig2 = px.bar(df.sort_values("On-Time %", ascending=True),
                      x="On-Time %", y="Supplier", orientation="h",
                      color="On-Time %",
                      color_continuous_scale=["#EF4444", "#F59E0B", "#10B981"],
                      range_color=[70, 100])
        fig2.update_layout(margin=dict(t=10, b=10, l=10, r=10), height=300,
                           xaxis_title="On-time %", yaxis_title=None,
                           paper_bgcolor="rgba(0,0,0,0)",
                           plot_bgcolor="rgba(0,0,0,0)",
                           coloraxis_showscale=False)
        fig2.update_traces(marker_line_width=0)
        st.plotly_chart(fig2, use_container_width=True)

# ============================================================
# TAB 2: COMPLAINTS / PMS
# ============================================================
with tab2:
    df_c = get_sample_complaints().copy()
    total = len(df_c)
    high_or_crit = df_c["Severity"].isin(["High", "Critical"]).sum()
    patient_harm = (df_c["Patient Harm"] == "Yes").sum()
    repeated = (df_c["Repeated"] == "Yes").sum()

    c1, c2, c3, c4 = st.columns(4)
    with c1: metric_card("Total Complaints", total, variant="info")
    with c2: metric_card("High / Critical", high_or_crit,
                          variant="danger" if high_or_crit > 0 else "success")
    with c3: metric_card("Patient Harm", patient_harm,
                          variant="danger" if patient_harm > 0 else "success")
    with c4: metric_card("Repeated Issues", repeated,
                          variant="warning" if repeated > 0 else "success")

    if patient_harm > 0:
        st.error(
            f"🚨 **{patient_harm} complaint(s) with reported patient harm.** "
            "Under MDR Article 87, serious incidents require timely reporting (typically within "
            "15 days; 2 days for serious public-health threat; 10 days for death or unanticipated "
            "serious deterioration in health)."
        )

    st.markdown("### Complaint log")
    def status_col(row):
        if row["Patient Harm"] == "Yes": return "🚨 Vigilance Review"
        if row["Repeated"] == "Yes": return "⚠️ Trend Review"
        if row["Severity"] in ("High", "Critical"): return "🔴 Escalated"
        return row["Status"]

    display = df_c.copy()
    display["QA Status"] = display.apply(status_col, axis=1)
    cols = ["Complaint ID", "Batch", "Country", "Type", "Severity",
            "Patient Harm", "Repeated", "Date", "QA Status"]
    st.dataframe(display[cols], use_container_width=True, hide_index=True)

    c_a, c_b, c_c = st.columns(3)
    with c_a:
        st.markdown("#### By type")
        tc = df_c["Type"].value_counts().reset_index()
        tc.columns = ["Type", "Count"]
        fig = px.bar(tc, x="Count", y="Type", orientation="h",
                     color_discrete_sequence=["#6366F1"])
        fig.update_layout(margin=dict(t=10, b=10, l=10, r=10), height=260,
                          xaxis_title=None, yaxis_title=None,
                          paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
        fig.update_traces(marker_line_width=0)
        st.plotly_chart(fig, use_container_width=True)

    with c_b:
        st.markdown("#### By severity")
        sc = df_c["Severity"].value_counts().reset_index()
        sc.columns = ["Severity", "Count"]
        fig2 = px.pie(sc, values="Count", names="Severity", hole=0.6,
                      color="Severity",
                      color_discrete_map={"Low": "#10B981", "Medium": "#F59E0B",
                                           "High": "#EF4444", "Critical": "#7F1D1D"})
        fig2.update_layout(margin=dict(t=10, b=10, l=10, r=10), height=260,
                           paper_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig2, use_container_width=True)

    with c_c:
        st.markdown("#### By country")
        cc = df_c["Country"].value_counts().reset_index()
        cc.columns = ["Country", "Count"]
        fig3 = px.bar(cc, x="Country", y="Count",
                      color_discrete_sequence=["#EC4899"])
        fig3.update_layout(margin=dict(t=10, b=10, l=10, r=10), height=260,
                           xaxis_title=None, yaxis_title=None,
                           paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
        fig3.update_traces(marker_line_width=0)
        st.plotly_chart(fig3, use_container_width=True)

# ============================================================
# TAB 3: LABEL / IFU
# ============================================================
with tab3:
    teach_box(
        "<strong>Why labels matter:</strong> Under MDR Annex I Chapter III (§23), every "
        "device sold in the EU must carry specific label and IFU information. Labelling "
        "errors are a leading cause of field-safety actions."
    )

    checklist = [
        ("Product name / trade name", True, "MDR Annex I §23.2(a)"),
        ("Batch / lot number or serial number", True, "MDR Annex I §23.2(g)"),
        ("Expiry date (or use-by date)", True, "MDR Annex I §23.2(h)"),
        ("Manufacturer name", True, "MDR Annex I §23.2(c)"),
        ("Manufacturer registered place of business", True, "MDR Annex I §23.2(c)"),
        ("Storage / handling conditions", True, "MDR Annex I §23.2(k)"),
        ("Warnings, precautions, contraindications", True, "MDR Annex I §23.4"),
        ("Instructions for Use available", True, "MDR Annex I §23.4"),
        ("CE marking with notified body number", True, "MDR Article 20"),
        ("UDI carrier", True, "MDR Article 27"),
        ("Sterile symbol (if applicable)", True, "MDR Annex I §23.2(i)"),
        ("Single-use symbol (if applicable)", True, "MDR Annex I §23.2(j)"),
        ("Authorised Representative info", True, "MDR Article 11"),
        ("Local language info for each market", True, "MDR Article 10(11)"),
    ]

    st.markdown("### Review checklist")
    st.caption("Untick any item missing or not yet verified.")

    state = []
    cols = st.columns(2)
    for i, (item, default, ref) in enumerate(checklist):
        with cols[i % 2]:
            ok = st.checkbox(item, value=default, key=f"label_{i}", help=ref)
            state.append((item, ok, ref))

    present = sum(1 for _, ok, _ in state if ok)
    total = len(state)
    score = round(100 * present / total)
    missing = [item for item, ok, _ in state if not ok]

    if score == 100:
        status, color, bg, fg = "Ready", "#10B981", "#D1FAE5", "#065F46"
        msg = "All standard label elements present. Ready for QA sign-off."
    elif score >= 85:
        status, color, bg, fg = "Needs Review", "#F59E0B", "#FEF3C7", "#92400E"
        msg = "Minor gaps. QA must review applicability before approving."
    else:
        status, color, bg, fg = "Not Ready", "#EF4444", "#FEE2E2", "#991B1B"
        msg = "Multiple required elements appear missing. Investigation needed."

    st.markdown(
        f"""
        <div style="background:{bg}; border-left:4px solid {color}; border-radius:14px;
                    padding:20px 26px; margin:16px 0; backdrop-filter: blur(14px);">
            <div style="font-size:0.85rem; color:{fg}; text-transform:uppercase;
                        letter-spacing:0.1em; font-weight:600;">Label Readiness</div>
            <div style="font-family: 'Fraunces', Georgia, serif; font-size:2.2rem;
                        font-weight:600; color:{fg}; margin-top:4px;">
                {score}% · {status}
            </div>
            <div style="color:{fg}; margin-top:6px;">{msg}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    c1, c2 = st.columns(2)
    c1.metric("Items present", f"{present} / {total}")
    c2.metric("Items missing", len(missing))
    st.progress(score / 100)

    if missing:
        st.markdown("### Missing items")
        for m in missing:
            ref = next(r for item, _, r in state if item == m)
            st.markdown(f"- **{m}** · _{ref}_")

    info_box(
        "<strong>Multilingual labelling:</strong> Under MDR Article 10(11), Member States may "
        "require label/IFU information in their official language(s) when the device reaches the user. "
        "Netherlands: Dutch · Germany: German · Belgium: Dutch/French (and German in some regions). "
        "Each market must be confirmed by qualified QA/RA personnel."
    )

footer()
