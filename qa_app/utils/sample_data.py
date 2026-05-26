"""
sample_data.py - All fictional sample data used across the app.
Keeping data in one place keeps pages consistent (same batches referenced everywhere).
"""
import pandas as pd
from datetime import datetime, timedelta


# ============================================================
# SPECIFICATIONS - simulated for an ophthalmic liquid product
# ============================================================
SPECS = {
    "pH": {"min": 6.8, "max": 7.4, "unit": "", "name": "pH"},
    "Fill Volume": {"min": 9.8, "max": 10.2, "unit": "mL", "name": "Fill Volume"},
    "Mixing Time": {"min": 28, "max": 35, "unit": "min", "name": "Mixing Time"},
    "Temperature": {"min": 20, "max": 25, "unit": "°C", "name": "Process Temperature"},
}


# ============================================================
# SAMPLE BATCHES
# ============================================================
def get_sample_batches():
    return pd.DataFrame([
        {"Batch": "BATCH-021", "Product": "VitreoClear 10mL", "Date": "2026-04-15",
         "pH": 7.1, "Fill Volume": 10.0, "Mixing Time": 32, "Temperature": 22.5,
         "Decision": "Approved", "Deviation": False},
        {"Batch": "BATCH-022", "Product": "VitreoClear 10mL", "Date": "2026-04-22",
         "pH": 7.0, "Fill Volume": 9.9, "Mixing Time": 30, "Temperature": 23.0,
         "Decision": "Approved", "Deviation": False},
        {"Batch": "BATCH-023", "Product": "RetinaPure 5mL", "Date": "2026-05-01",
         "pH": 7.6, "Fill Volume": 10.1, "Mixing Time": 31, "Temperature": 22.8,
         "Decision": "Hold", "Deviation": True},
        {"Batch": "BATCH-024", "Product": "VitreoClear 10mL", "Date": "2026-05-08",
         "pH": 7.2, "Fill Volume": 9.7, "Mixing Time": 33, "Temperature": 24.1,
         "Decision": "Hold", "Deviation": True},
        {"Batch": "BATCH-025", "Product": "RetinaPure 5mL", "Date": "2026-05-12",
         "pH": 7.0, "Fill Volume": 10.0, "Mixing Time": 29, "Temperature": 22.0,
         "Decision": "Approved", "Deviation": False},
        {"Batch": "BATCH-026", "Product": "VitreoClear 10mL", "Date": "2026-05-15",
         "pH": 7.3, "Fill Volume": 10.1, "Mixing Time": 34, "Temperature": 23.4,
         "Decision": "Needs QA Review", "Deviation": True},
        {"Batch": "BATCH-027", "Product": "OcuBalance 15mL", "Date": "2026-05-18",
         "pH": 6.9, "Fill Volume": 14.9, "Mixing Time": 31, "Temperature": 22.7,
         "Decision": "Approved", "Deviation": False},
        {"Batch": "BATCH-028", "Product": "VitreoClear 10mL", "Date": "2026-05-21",
         "pH": 7.1, "Fill Volume": 10.0, "Mixing Time": 30, "Temperature": 22.9,
         "Decision": "Approved", "Deviation": False},
    ])


# ============================================================
# DEVIATIONS
# ============================================================
def get_sample_deviations():
    return pd.DataFrame([
        {"Deviation ID": "DEV-2026-014", "Batch": "BATCH-023", "Issue Type": "Out-of-specification",
         "Severity": "Major", "Date": "2026-05-01", "Status": "Closed",
         "Description": "pH measured at 7.6, above specification limit of 7.4"},
        {"Deviation ID": "DEV-2026-015", "Batch": "BATCH-024", "Issue Type": "Out-of-specification",
         "Severity": "Major", "Date": "2026-05-08", "Status": "In Progress",
         "Description": "Fill volume 9.7 mL, below specification limit of 9.8 mL"},
        {"Deviation ID": "DEV-2026-016", "Batch": "BATCH-026", "Issue Type": "Documentation missing",
         "Severity": "Minor", "Date": "2026-05-15", "Status": "Open",
         "Description": "Operator signature missing on page 4 of batch record"},
        {"Deviation ID": "DEV-2026-017", "Batch": "BATCH-026", "Issue Type": "Equipment issue",
         "Severity": "Minor", "Date": "2026-05-16", "Status": "Open",
         "Description": "Mixing tank temperature probe drift noted; recalibrated mid-batch"},
    ])


# ============================================================
# CAPAs
# ============================================================
def get_sample_capas():
    today = datetime.now().date()
    return pd.DataFrame([
        {"CAPA ID": "CAPA-2026-008", "Related Deviation": "DEV-2026-014",
         "Root Cause": "pH meter not calibrated before batch start",
         "Corrective Action": "Recalibrated pH meter; retested affected batches",
         "Preventive Action": "Updated SOP-009 to require daily calibration log review",
         "Owner": "M. van Dijk", "Due Date": str(today - timedelta(days=20)),
         "Status": "Closed", "Effectiveness Check": "Pass"},
        {"CAPA ID": "CAPA-2026-009", "Related Deviation": "DEV-2026-015",
         "Root Cause": "Filling line nozzle wear caused under-fill",
         "Corrective Action": "Replaced filling nozzle assembly",
         "Preventive Action": "Added nozzle wear inspection to preventive maintenance plan",
         "Owner": "J. Bakker", "Due Date": str(today + timedelta(days=14)),
         "Status": "In Progress", "Effectiveness Check": "Pending"},
        {"CAPA ID": "CAPA-2026-010", "Related Deviation": "DEV-2026-016",
         "Root Cause": "Operator distracted during signing step",
         "Corrective Action": "Retroactive signature collected with witness",
         "Preventive Action": "Added pre-release signature audit step to batch record review",
         "Owner": "S. Hansen", "Due Date": str(today - timedelta(days=3)),
         "Status": "Open", "Effectiveness Check": "Pending"},
        {"CAPA ID": "CAPA-2026-011", "Related Deviation": "DEV-2026-017",
         "Root Cause": "Temperature probe out of calibration interval",
         "Corrective Action": "Replaced probe and recalibrated",
         "Preventive Action": "Moved probe to shorter calibration interval (30 days)",
         "Owner": "L. Yamamoto", "Due Date": str(today + timedelta(days=21)),
         "Status": "Open", "Effectiveness Check": "Pending"},
        {"CAPA ID": "CAPA-2026-012", "Related Deviation": "DEV-2026-013",
         "Root Cause": "Supplier delivered packaging out of agreed dimensions",
         "Corrective Action": "Rejected supplier lot; sourced replacement",
         "Preventive Action": "Added incoming dimensional inspection at goods receipt",
         "Owner": "M. van Dijk", "Due Date": str(today + timedelta(days=7)),
         "Status": "In Progress", "Effectiveness Check": "Pending"},
    ])


# ============================================================
# SOPs
# ============================================================
def get_sample_sops():
    return pd.DataFrame([
        {"SOP ID": "SOP-001", "Title": "Batch Record Review", "Version": "v3.2",
         "Status": "Approved", "Owner": "QA Manager",
         "Purpose": "Define how QA reviews batch records before release decision",
         "Scope": "All finished product batches"},
        {"SOP ID": "SOP-002", "Title": "Deviation Handling", "Version": "v2.5",
         "Status": "Approved", "Owner": "QA Manager",
         "Purpose": "Define how deviations are identified, documented, and investigated",
         "Scope": "All manufacturing and QC activities"},
        {"SOP ID": "SOP-003", "Title": "CAPA Management", "Version": "v2.0",
         "Status": "Approved", "Owner": "QA Manager",
         "Purpose": "Define corrective and preventive action lifecycle and effectiveness checks",
         "Scope": "All quality issues requiring CAPA"},
        {"SOP ID": "SOP-004", "Title": "Complaint Handling", "Version": "v1.8",
         "Status": "Approved", "Owner": "Regulatory Affairs",
         "Purpose": "Define complaint intake, investigation, and reportability assessment",
         "Scope": "All post-market complaints"},
        {"SOP ID": "SOP-005", "Title": "Training Management", "Version": "v1.4",
         "Status": "Approved", "Owner": "HR & QA",
         "Purpose": "Define training requirements, records, and competency assessment",
         "Scope": "All personnel performing controlled tasks"},
        {"SOP ID": "SOP-006", "Title": "Document Control", "Version": "v2.1",
         "Status": "Approved", "Owner": "Document Controller",
         "Purpose": "Define document lifecycle: draft, review, approval, distribution, retirement",
         "Scope": "All controlled documents"},
        {"SOP ID": "SOP-007", "Title": "Supplier Quality Review", "Version": "v1.6",
         "Status": "Under Review", "Owner": "QA Manager",
         "Purpose": "Define supplier qualification, monitoring, and re-evaluation",
         "Scope": "All critical material and service suppliers"},
        {"SOP ID": "SOP-008", "Title": "Label and IFU Review", "Version": "v1.2",
         "Status": "Approved", "Owner": "Regulatory Affairs",
         "Purpose": "Define review process for labels and instructions for use",
         "Scope": "All product labels and IFUs"},
        {"SOP ID": "SOP-009", "Title": "Equipment Calibration Review", "Version": "v2.0",
         "Status": "Approved", "Owner": "Engineering & QA",
         "Purpose": "Define calibration program, intervals, and verification",
         "Scope": "All measurement equipment used for product release"},
        {"SOP ID": "SOP-010", "Title": "Cleaning Record Review", "Version": "v1.0",
         "Status": "Draft", "Owner": "Production & QA",
         "Purpose": "Define cleaning verification and record review process",
         "Scope": "All product-contact equipment between batches"},
    ])


# ============================================================
# TRAINING MATRIX
# ============================================================
def get_sample_training():
    # R+C = Required + Completed, R+M = Required + Missing, N/A = Not Required
    return pd.DataFrame([
        {"Employee": "M. van Dijk", "Role": "QA Officer",
         "SOP-001": "R+C", "SOP-002": "R+C", "SOP-003": "R+C",
         "SOP-004": "R+C", "SOP-005": "R+C", "SOP-006": "R+C"},
        {"Employee": "J. Bakker", "Role": "Production Operator",
         "SOP-001": "R+C", "SOP-002": "R+C", "SOP-003": "N/A",
         "SOP-004": "N/A", "SOP-005": "R+C", "SOP-006": "R+M"},
        {"Employee": "S. Hansen", "Role": "QC Technician",
         "SOP-001": "R+C", "SOP-002": "R+M", "SOP-003": "N/A",
         "SOP-004": "N/A", "SOP-005": "R+C", "SOP-006": "R+C"},
        {"Employee": "L. Yamamoto", "Role": "Regulatory Affairs Specialist",
         "SOP-001": "N/A", "SOP-002": "R+C", "SOP-003": "R+C",
         "SOP-004": "R+C", "SOP-005": "R+C", "SOP-006": "R+C"},
        {"Employee": "A. Petrov", "Role": "Warehouse Operator",
         "SOP-001": "N/A", "SOP-002": "R+M", "SOP-003": "N/A",
         "SOP-004": "N/A", "SOP-005": "R+C", "SOP-006": "R+C"},
        {"Employee": "K. de Boer", "Role": "Production Operator",
         "SOP-001": "R+C", "SOP-002": "R+C", "SOP-003": "N/A",
         "SOP-004": "N/A", "SOP-005": "R+M", "SOP-006": "R+C"},
        {"Employee": "R. Mehta", "Role": "QC Technician",
         "SOP-001": "R+C", "SOP-002": "R+C", "SOP-003": "N/A",
         "SOP-004": "N/A", "SOP-005": "R+C", "SOP-006": "R+C"},
    ])


# ============================================================
# DOCUMENT CONTROL
# ============================================================
def get_sample_documents():
    today = datetime.now().date()
    return pd.DataFrame([
        {"Doc ID": "QM-001", "Title": "Quality Manual", "Version": "v4.0",
         "Status": "Approved", "Effective Date": "2025-01-15",
         "Next Review": str(today + timedelta(days=240)), "Owner": "QA Manager"},
        {"Doc ID": "SOP-001", "Title": "Batch Record Review", "Version": "v3.2",
         "Status": "Approved", "Effective Date": "2025-09-01",
         "Next Review": str(today + timedelta(days=120)), "Owner": "QA Manager"},
        {"Doc ID": "SOP-002", "Title": "Deviation Handling", "Version": "v2.5",
         "Status": "Approved", "Effective Date": "2025-08-12",
         "Next Review": str(today + timedelta(days=90)), "Owner": "QA Manager"},
        {"Doc ID": "SOP-007", "Title": "Supplier Quality Review", "Version": "v1.6",
         "Status": "Under Review", "Effective Date": "2024-06-01",
         "Next Review": str(today - timedelta(days=15)), "Owner": "QA Manager"},
        {"Doc ID": "SOP-010", "Title": "Cleaning Record Review", "Version": "v1.0",
         "Status": "Draft", "Effective Date": "—",
         "Next Review": "—", "Owner": "Production & QA"},
        {"Doc ID": "WI-014", "Title": "pH Meter Calibration Work Instruction", "Version": "v2.1",
         "Status": "Approved", "Effective Date": "2025-11-01",
         "Next Review": str(today - timedelta(days=5)), "Owner": "QC Lead"},
        {"Doc ID": "WI-022", "Title": "Mixing Tank Cleaning WI", "Version": "v1.5",
         "Status": "Approved", "Effective Date": "2025-07-20",
         "Next Review": str(today + timedelta(days=200)), "Owner": "Production Lead"},
        {"Doc ID": "FORM-007", "Title": "Deviation Report Form", "Version": "v3.0",
         "Status": "Approved", "Effective Date": "2025-09-10",
         "Next Review": str(today + timedelta(days=180)), "Owner": "QA Manager"},
    ])


# ============================================================
# COMPLAINTS / PMS
# ============================================================
def get_sample_complaints():
    return pd.DataFrame([
        {"Complaint ID": "CMP-2026-031", "Batch": "BATCH-021", "Country": "Netherlands",
         "Type": "Packaging Defect", "Severity": "Low", "Patient Harm": "No",
         "Repeated": "No", "Date": "2026-04-20", "Status": "Closed"},
        {"Complaint ID": "CMP-2026-032", "Batch": "BATCH-023", "Country": "Germany",
         "Type": "Product Performance", "Severity": "Medium", "Patient Harm": "No",
         "Repeated": "Yes", "Date": "2026-05-03", "Status": "Under Investigation"},
        {"Complaint ID": "CMP-2026-033", "Batch": "BATCH-023", "Country": "Netherlands",
         "Type": "Product Performance", "Severity": "Medium", "Patient Harm": "No",
         "Repeated": "Yes", "Date": "2026-05-05", "Status": "Under Investigation"},
        {"Complaint ID": "CMP-2026-034", "Batch": "BATCH-024", "Country": "France",
         "Type": "Adverse Event", "Severity": "High", "Patient Harm": "Yes",
         "Repeated": "No", "Date": "2026-05-10", "Status": "Escalated"},
        {"Complaint ID": "CMP-2026-035", "Batch": "BATCH-022", "Country": "Belgium",
         "Type": "Labeling Issue", "Severity": "Low", "Patient Harm": "No",
         "Repeated": "No", "Date": "2026-05-11", "Status": "Closed"},
        {"Complaint ID": "CMP-2026-036", "Batch": "BATCH-025", "Country": "Netherlands",
         "Type": "Packaging Defect", "Severity": "Medium", "Patient Harm": "No",
         "Repeated": "No", "Date": "2026-05-14", "Status": "Under Investigation"},
        {"Complaint ID": "CMP-2026-037", "Batch": "BATCH-027", "Country": "Spain",
         "Type": "Product Performance", "Severity": "Critical", "Patient Harm": "Yes",
         "Repeated": "No", "Date": "2026-05-20", "Status": "Escalated"},
    ])


# ============================================================
# SUPPLIERS
# ============================================================
def get_sample_suppliers():
    return pd.DataFrame([
        {"Supplier": "PrecisionVials BV", "Item": "Glass vials (5mL/10mL/15mL)",
         "Approved": "Yes", "Defects (last 90d)": 2, "On-Time %": 98,
         "Last Review": "2026-02-10", "Status": "Approved"},
        {"Supplier": "PureChem GmbH", "Item": "Sodium chloride (USP)",
         "Approved": "Yes", "Defects (last 90d)": 0, "On-Time %": 100,
         "Last Review": "2026-01-22", "Status": "Approved"},
        {"Supplier": "OptiCap Industries", "Item": "Tamper-evident caps",
         "Approved": "Yes", "Defects (last 90d)": 7, "On-Time %": 89,
         "Last Review": "2026-03-15", "Status": "Watchlist"},
        {"Supplier": "ClearLabel SARL", "Item": "Multilingual labels",
         "Approved": "Yes", "Defects (last 90d)": 1, "On-Time %": 95,
         "Last Review": "2026-02-28", "Status": "Approved"},
        {"Supplier": "FlexPack Solutions", "Item": "Outer cartons",
         "Approved": "No", "Defects (last 90d)": 12, "On-Time %": 72,
         "Last Review": "2026-04-05", "Status": "Blocked"},
        {"Supplier": "SteriSeal Co.", "Item": "Aluminum foil seals",
         "Approved": "Yes", "Defects (last 90d)": 0, "On-Time %": 100,
         "Last Review": "2026-01-15", "Status": "Approved"},
        {"Supplier": "BioPolymer Tech", "Item": "Plastic dropper assemblies",
         "Approved": "Yes", "Defects (last 90d)": 4, "On-Time %": 92,
         "Last Review": "2026-03-01", "Status": "Watchlist"},
    ])
