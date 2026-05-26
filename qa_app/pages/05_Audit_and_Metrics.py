"""
Audit & Metrics — audit readiness self-assessment + QA trend dashboard.
"""
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
from utils.ui import (
    setup_page, page_header, footer, teach_box, metric_card,
    info_box,
)
from utils.sample_data import (
    get_sample_batches, get_sample_deviations, get_sample_capas,
    get_sample_complaints, get_sample_suppliers,
)

setup_page("Audit & Metrics", icon="📊")
page_header(
    "Audit & Metrics",
    "Self-assess audit readiness across 10 areas, and visualize QA trends.",
    icon="📊",
)

teach_box(
    "<strong>Why both views?</strong> An auditor doesn't just check that you have a QMS — "
    "they check that you <em>run</em> it. QA metrics (trends across deviations, CAPAs, complaints, "
    "supplier defects) are how you demonstrate the system is alive and working."
)

# ============================================================
# AUDIT SELF-ASSESSMENT
# ============================================================
st.markdown("## 🔍 Audit readiness self-assessment")
st.caption("Score yourself honestly across 10 areas.")

categories = [
    "Batch documentation complete",
    "Test results within specification",
    "Deviations documented and investigated",
    "CAPAs tracked and closed on time",
    "SOPs approved and current",
    "Training records complete",
    "Complaints / PMS reviewed",
    "Supplier records reviewed",
    "Label / IFU review complete",
    "Document control current",
]
defaults = [85, 92, 88, 70, 80, 78, 75, 82, 90, 72]

scores = []
sc_cols = st.columns(2)
for i, (cat, default) in enumerate(zip(categories, defaults)):
    with sc_cols[i % 2]:
        val = st.slider(cat, 0, 100, default, 5, key=f"score_{i}")
        scores.append(val)

overall = round(sum(scores) / len(scores))

if overall >= 90:
    status, color, bg, fg = "Audit Ready", "#10B981", "#D1FAE5", "#065F46"
elif overall >= 70:
    status, color, bg, fg = "Minor Gaps", "#F59E0B", "#FEF3C7", "#92400E"
elif overall >= 50:
    status, color, bg, fg = "Major Gaps", "#EF4444", "#FEE2E2", "#991B1B"
else:
    status, color, bg, fg = "Not Audit Ready", "#991B1B", "#FEE2E2", "#7F1D1D"

st.markdown(
    f"""
    <div style="background:{bg}; border-left:4px solid {color}; border-radius:16px;
                padding:26px 30px; margin:20px 0; backdrop-filter: blur(14px);">
        <div style="font-size:0.85rem; color:{fg}; text-transform:uppercase;
                    letter-spacing:0.1em; font-weight:600;">Audit Readiness</div>
        <div style="font-family: 'Fraunces', Georgia, serif; font-size:3.4rem;
                    font-weight:600; color:{fg}; line-height:1; margin:8px 0;">
            {overall}%
        </div>
        <div style="font-size:1.35rem; font-weight:600; color:{fg};">{status}</div>
    </div>
    """,
    unsafe_allow_html=True,
)
st.progress(overall / 100)

c_a, c_b = st.columns([1, 1])
with c_a:
    st.markdown("#### Category radar")
    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(
        r=scores + [scores[0]],
        theta=categories + [categories[0]],
        fill="toself",
        line=dict(color="#6366F1", width=2),
        fillcolor="rgba(99, 102, 241, 0.22)",
    ))
    fig.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 100],
                                     gridcolor="rgba(148,163,184,0.3)")),
        showlegend=False, height=420,
        margin=dict(t=20, b=20, l=20, r=20),
        paper_bgcolor="rgba(0,0,0,0)",
    )
    st.plotly_chart(fig, use_container_width=True)

with c_b:
    st.markdown("#### Top gaps")
    cs = pd.DataFrame({"Category": categories, "Score": scores}).sort_values("Score").head(5)
    for _, row in cs.iterrows():
        bar = "#EF4444" if row["Score"] < 70 else ("#F59E0B" if row["Score"] < 85 else "#10B981")
        st.markdown(
            f"""
            <div style="margin-bottom:14px;">
                <div style="display:flex; justify-content:space-between;
                            font-size:0.92rem; color:#0F172A; margin-bottom:5px;">
                    <span>{row['Category']}</span>
                    <strong>{row['Score']}%</strong>
                </div>
                <div style="background:rgba(226,232,240,0.5); border-radius:999px; height:8px;">
                    <div style="background:linear-gradient(90deg, {bar}, {bar}AA);
                                height:100%; width:{row['Score']}%; border-radius:999px;
                                transition: width 0.6s ease;"></div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

# ============================================================
# METRICS DASHBOARD
# ============================================================
st.markdown("---")
st.markdown("## 📈 QA metrics dashboard")

batches = get_sample_batches()
deviations = get_sample_deviations()
capas = get_sample_capas()
complaints = get_sample_complaints()
suppliers = get_sample_suppliers()

m1, m2, m3, m4, m5 = st.columns(5)
with m1: metric_card("Batches", len(batches), variant="info")
with m2:
    pct = round(100 * (batches["Decision"] == "Approved").sum() / len(batches))
    metric_card("Approval %", f"{pct}%",
                 variant="success" if pct >= 80 else "warning")
with m3:
    od = (deviations["Status"] != "Closed").sum()
    metric_card("Open Deviations", od,
                 variant="warning" if od > 0 else "success")
with m4:
    oc = ((pd.to_datetime(capas["Due Date"]).dt.date < datetime.now().date()) &
          (capas["Status"] != "Closed")).sum()
    metric_card("Overdue CAPAs", oc,
                 variant="danger" if oc > 0 else "success")
with m5:
    hc = complaints["Severity"].isin(["High", "Critical"]).sum()
    metric_card("High Complaints", hc,
                 variant="danger" if hc > 0 else "success")

c1, c2 = st.columns(2)
with c1:
    st.markdown("#### pH trend by batch")
    fig = px.line(batches, x="Batch", y="pH", markers=True,
                  color_discrete_sequence=["#6366F1"])
    fig.add_hrect(y0=6.8, y1=7.4, fillcolor="#10B981", opacity=0.12, line_width=0,
                  annotation_text="Spec range", annotation_position="top left")
    fig.update_layout(height=300, margin=dict(t=10, b=10, l=10, r=10),
                      yaxis=dict(range=[6.5, 7.8]),
                      paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig, use_container_width=True)

with c2:
    st.markdown("#### Fill volume trend")
    fig = px.line(batches, x="Batch", y="Fill Volume", markers=True,
                  color_discrete_sequence=["#06B6D4"])
    fig.add_hrect(y0=9.8, y1=10.2, fillcolor="#10B981", opacity=0.12, line_width=0,
                  annotation_text="Spec range", annotation_position="top left")
    fig.update_layout(height=300, margin=dict(t=10, b=10, l=10, r=10),
                      paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig, use_container_width=True)

c3, c4 = st.columns(2)
with c3:
    st.markdown("#### Batch decisions")
    dc = batches["Decision"].value_counts().reset_index()
    dc.columns = ["Decision", "Count"]
    fig = px.pie(dc, values="Count", names="Decision", hole=0.6,
                 color="Decision",
                 color_discrete_map={"Approved": "#10B981", "Hold": "#EF4444",
                                      "Needs QA Review": "#F59E0B"})
    fig.update_layout(height=300, margin=dict(t=10, b=10, l=10, r=10),
                      paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig, use_container_width=True)

with c4:
    st.markdown("#### CAPA status")
    cs = capas["Status"].value_counts().reset_index()
    cs.columns = ["Status", "Count"]
    fig = px.bar(cs, x="Status", y="Count", color="Status",
                 color_discrete_map={"Open": "#6366F1", "In Progress": "#F59E0B",
                                      "Closed": "#10B981"})
    fig.update_layout(height=300, margin=dict(t=10, b=10, l=10, r=10),
                      xaxis_title=None, paper_bgcolor="rgba(0,0,0,0)",
                      plot_bgcolor="rgba(0,0,0,0)", showlegend=False)
    fig.update_traces(marker_line_width=0)
    st.plotly_chart(fig, use_container_width=True)

footer()
