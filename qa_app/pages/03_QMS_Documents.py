"""
QMS Documents — SOPs, document control, training matrix in one cohesive view.
"""
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
from utils.ui import (
    setup_page, page_header, footer, teach_box, metric_card,
    status_badge, info_box,
)
from utils.sample_data import (
    get_sample_sops, get_sample_documents, get_sample_training,
)

setup_page("QMS Documents", icon="📋")
page_header(
    "QMS Documents",
    "SOPs, document control, and training matrix — the documented backbone of the QMS.",
    icon="📋",
)

teach_box(
    "<strong>Why this matters:</strong> Under ISO 13485 §4.2.4 (document control) and §6.2 "
    "(competence), every controlled task must have an approved current SOP, and every person "
    "performing it must have documented training. This page brings them together."
)

tab1, tab2, tab3 = st.tabs(["📚 SOPs", "📑 Document Control", "👥 Training Matrix"])

# ============================================================
# TAB 1: SOPs
# ============================================================
with tab1:
    df = get_sample_sops()
    approved = (df["Status"] == "Approved").sum()
    draft = (df["Status"] == "Draft").sum()
    under_review = (df["Status"] == "Under Review").sum()

    c1, c2, c3 = st.columns(3)
    with c1: metric_card("Approved", approved, variant="success")
    with c2: metric_card("Under Review", under_review, variant="info")
    with c3: metric_card("Draft", draft, variant="warning")

    if draft > 0:
        st.warning(
            f"⚠️ **{draft} SOP(s) in Draft.** Drafts are not approved for use. "
            "Personnel must use the current approved version."
        )

    st.markdown("### Procedures")
    status_filter = st.multiselect("Filter by status",
                                    options=["Approved", "Under Review", "Draft"],
                                    default=["Approved", "Under Review", "Draft"])
    filtered = df[df["Status"].isin(status_filter)]

    cols = st.columns(2)
    for idx, (_, sop) in enumerate(filtered.iterrows()):
        col = cols[idx % 2]
        border = {"Approved": "#10B981", "Under Review": "#6366F1", "Draft": "#F59E0B"}[sop["Status"]]
        with col:
            st.markdown(
                f"""
                <div class="glass-card" style="border-left:4px solid {border}; margin-bottom:14px;">
                    <div style="display:flex; justify-content:space-between; align-items:flex-start;
                                margin-bottom:8px;">
                        <div>
                            <div style="font-size:0.78rem; color:#64748B; font-weight:600;
                                        letter-spacing:0.05em;">{sop['SOP ID']} · {sop['Version']}</div>
                            <div style="font-size:1.08rem; font-weight:700; color:#0F172A; margin-top:2px;">
                                {sop['Title']}
                            </div>
                        </div>
                        <div>{status_badge(sop['Status'])}</div>
                    </div>
                    <div style="font-size:0.9rem; color:#475569; line-height:1.6; margin-top:8px;">
                        <strong>Purpose:</strong> {sop['Purpose']}<br>
                        <strong>Scope:</strong> {sop['Scope']}<br>
                        <strong>Owner:</strong> {sop['Owner']}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

# ============================================================
# TAB 2: DOCUMENT CONTROL
# ============================================================
with tab2:
    df = get_sample_documents().copy()
    today = datetime.now().date()

    def overdue(row):
        nr = row["Next Review"]
        if nr == "—" or pd.isna(nr):
            return False
        try:
            return pd.to_datetime(nr).date() < today
        except Exception:
            return False

    df["Review Overdue"] = df.apply(overdue, axis=1)

    approved_d = (df["Status"] == "Approved").sum()
    draft_d = (df["Status"] == "Draft").sum()
    review_d = (df["Status"] == "Under Review").sum()
    overdue_d = df["Review Overdue"].sum()

    c1, c2, c3, c4 = st.columns(4)
    with c1: metric_card("Approved", approved_d, variant="success")
    with c2: metric_card("Under Review", review_d, variant="info")
    with c3: metric_card("Draft", draft_d, variant="warning")
    with c4: metric_card("Review Overdue", overdue_d,
                          variant="danger" if overdue_d > 0 else "success")

    if overdue_d > 0:
        st.warning(
            f"⚠️ **{overdue_d} document(s) past their review date.** "
            "Overdue reviews are a common audit finding."
        )

    st.markdown("### Document register")
    display = df.copy()
    display["Status"] = display.apply(
        lambda r: "🔴 Review Overdue" if r["Review Overdue"] else r["Status"], axis=1
    )
    cols_show = ["Doc ID", "Title", "Version", "Status", "Effective Date", "Next Review", "Owner"]
    st.dataframe(display[cols_show], use_container_width=True, hide_index=True)

    info_box(
        "<strong>ISO 13485 §4.2.4 essentials:</strong> the current approved version of every "
        "document must be available at points of use, obsolete versions must be removed, and "
        "changes must follow a controlled review-and-approve process."
    )

# ============================================================
# TAB 3: TRAINING MATRIX
# ============================================================
with tab3:
    df_t = get_sample_training()
    sop_cols = [c for c in df_t.columns if c.startswith("SOP-")]

    all_required = 0
    all_completed = 0
    all_gaps = 0
    gap_list = []
    for _, row in df_t.iterrows():
        for c in sop_cols:
            if row[c] == "R+C":
                all_required += 1; all_completed += 1
            elif row[c] == "R+M":
                all_required += 1; all_gaps += 1
                gap_list.append((row["Employee"], row["Role"], c))

    completion_rate = round(100 * all_completed / all_required, 1) if all_required else 0
    affected = len({g[0] for g in gap_list})

    c1, c2, c3, c4 = st.columns(4)
    with c1: metric_card("Employees", len(df_t), variant="info")
    with c2: metric_card("Completion", f"{completion_rate}%",
                          variant="success" if completion_rate >= 95 else "warning")
    with c3: metric_card("Training Gaps", all_gaps,
                          variant="success" if all_gaps == 0 else "danger")
    with c4: metric_card("Affected", affected,
                          variant="success" if affected == 0 else "warning")

    if all_gaps > 0:
        st.warning(
            f"⚠️ **{all_gaps} training gap(s) across {affected} employee(s).** "
            "Personnel should not perform controlled tasks without documented current training."
        )

    st.markdown("### Matrix")
    st.caption("**Legend:** R+C = Required + Completed · R+M = Required + Missing · N/A = Not Required")

    def style_cell(val):
        if val == "R+C":
            return "background-color: #D1FAE5; color: #065F46; text-align: center; font-weight: 600;"
        if val == "R+M":
            return "background-color: #FEE2E2; color: #991B1B; text-align: center; font-weight: 600;"
        if val == "N/A":
            return "background-color: #F1F5F9; color: #94A3B8; text-align: center;"
        return ""

    styler = df_t.style.applymap(style_cell, subset=sop_cols)
    st.dataframe(styler, use_container_width=True, hide_index=True, height=300)

    if gap_list:
        st.markdown("### 🔴 Training gaps (action required)")
        gap_df = pd.DataFrame(gap_list, columns=["Employee", "Role", "Missing SOP"])
        st.dataframe(gap_df, use_container_width=True, hide_index=True)

footer()
