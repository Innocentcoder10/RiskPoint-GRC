import streamlit as st
import pandas as pd
import plotly.express as px
import bcrypt

from database.db import SessionLocal
from database.db import engine
from database.models import Base
from database.models import (
    Risk,
    Vendor,
    AuditFinding,
    DPIA,
    DataInventory,
    ComplianceAssessment,
    CAPA,
    User,
    Incident
)

from ai_engine.policy_analyzer import analyze_policy

from utils.pdf_generator import generate_pdf_report

# ---------------------------------
# DATABASE SESSION
# ---------------------------------

# CREATE DATABASE TABLES
Base.metadata.create_all(bind=engine)

db = SessionLocal()
# ---------------------------------
# SESSION STATE
# ---------------------------------

if "logged_in" not in st.session_state:

    st.session_state.logged_in = False

if "role" not in st.session_state:

    st.session_state.role = None

if "username" not in st.session_state:

    st.session_state.username = None

# ---------------------------------
# PAGE CONFIG
# ---------------------------------

st.set_page_config(
    page_title="RiskPoint GRC",
    layout="wide"
)
st.markdown("""
<style>

/* =========================================================
GLOBAL APP BACKGROUND
========================================================= */

.stApp {

    background:
        linear-gradient(
            135deg,
            #020617 0%,
            #0f172a 35%,
            #111827 65%,
            #1e293b 100%
        );

    color: #f8fafc;

    font-family: "Inter", sans-serif;
}

/* =========================================================
MAIN CONTENT CONTAINER
========================================================= */

.main .block-container {

    padding-top: 2rem;

    padding-left: 3rem;

    padding-right: 3rem;

    padding-bottom: 3rem;
}

/* =========================================================
SIDEBAR
========================================================= */

section[data-testid="stSidebar"] {

    background:
        linear-gradient(
            180deg,
            #020617 0%,
            #0f172a 50%,
            #111827 100%
        );

    border-right: 2px solid #334155;
}

/* =========================================================
SAFE FORM LABELS
========================================================= */

.stTextInput label,
.stTextArea label,
.stSelectbox label,
.stSlider label,
.stDateInput label,
.stFileUploader label {

    color: #f8fafc !important;

    font-size: 16px !important;

    font-weight: 600 !important;
}

/* =========================================================
SIDEBAR TEXT
========================================================= */

/* =========================================================
SIDEBAR SAFE TEXT FIX
========================================================= */

section[data-testid="stSidebar"] {

    color: white !important;
}

/* Sidebar labels */

section[data-testid="stSidebar"] label {

    color: white !important;

    font-size: 18px !important;

    font-weight: 500 !important;
}
/* SAFE SIDEBAR NAVIGATION FIX */

section[data-testid="stSidebar"] [role="radiogroup"] {

    color: white !important;
}

section[data-testid="stSidebar"] [data-baseweb="radio"] {

    color: white !important;

    visibility: visible !important;

    opacity: 1 !important;
}
            
/* Sidebar markdown */

section[data-testid="stSidebar"] p {

    color: white !important;
}


/* =========================================================
MAIN TITLES
========================================================= */

h1 {

    color: #38bdf8 !important;

    font-size: 52px !important;

    font-weight: 800 !important;

    letter-spacing: 1px;

    text-shadow:
        0px 0px 20px rgba(56,189,248,0.45);
}

/* =========================================================
SUBHEADINGS
========================================================= */

h2, h3 {

    color: #f8fafc !important;

    font-weight: 700 !important;
}


/* =========================================================
TEXT INPUT
========================================================= */

.stTextInput input {

    background-color: #1e293b !important;

    color: white !important;

    border: 2px solid #64748b !important;

    border-radius: 14px !important;

    padding: 12px !important;

    font-size: 16px !important;

    transition: 0.3s ease;
}

/* =========================================================
TEXT INPUT FOCUS
========================================================= */

.stTextInput input:focus {

    border: 2px solid #38bdf8 !important;

    box-shadow:
        0px 0px 15px rgba(56,189,248,0.45);
}

/* =========================================================
TEXT AREA
========================================================= */

.stTextArea textarea {

    background-color: #1e293b !important;

    color: white !important;

    border: 2px solid #64748b !important;

    border-radius: 14px !important;

    font-size: 16px !important;

    transition: 0.3s ease;
}

/* =========================================================
TEXT AREA FOCUS
========================================================= */

.stTextArea textarea:focus {

    border: 2px solid #38bdf8 !important;

    box-shadow:
        0px 0px 15px rgba(56,189,248,0.45);
}

/* =========================================================
SELECTBOX
========================================================= */

.stSelectbox div[data-baseweb="select"] {

    background-color: #1e293b !important;

    border: 2px solid #64748b !important;

    border-radius: 14px !important;

    color: white !important;

    transition: 0.3s ease;
}

/* =========================================================
SELECTBOX TEXT
========================================================= */

.stSelectbox * {

    color: white !important;
}

/* =========================================================
DROPDOWN MENU
========================================================= */

div[role="listbox"] {

    background-color: #0f172a !important;

    border: 1px solid #334155 !important;

    color: white !important;
}

/* =========================================================
DROPDOWN OPTIONS
========================================================= */

div[role="option"] {

    background-color: #0f172a !important;

    color: white !important;
}

/* =========================================================
DROPDOWN HOVER
========================================================= */

div[role="option"]:hover {

    background-color: #1e293b !important;
}

/* =========================================================
SLIDER
========================================================= */

.stSlider {

    color: #38bdf8 !important;
}

/* =========================================================
BUTTONS
========================================================= */

.stButton > button {

    background:
        linear-gradient(
            90deg,
            #0ea5e9,
            #2563eb
        );

    color: white !important;

    border: none !important;

    border-radius: 14px !important;

    padding: 12px 24px !important;

    font-size: 16px !important;

    font-weight: 700 !important;

    transition: 0.3s ease;

    box-shadow:
        0px 4px 15px rgba(14,165,233,0.35);
}

/* =========================================================
BUTTON HOVER
========================================================= */

.stButton > button:hover {

    transform: translateY(-2px);

    background:
        linear-gradient(
            90deg,
            #0284c7,
            #1d4ed8
        );

    box-shadow:
        0px 8px 20px rgba(14,165,233,0.5);
}

/* =========================================================
METRIC CARDS
========================================================= */

div[data-testid="metric-container"] {

    background:
        linear-gradient(
            145deg,
            #1e293b,
            #0f172a
        );

    border: 1px solid #334155;

    border-radius: 18px;

    padding: 20px;

    box-shadow:
        0px 4px 20px rgba(0,0,0,0.45);

    transition: 0.3s ease;
}

/* =========================================================
METRIC CARD HOVER
========================================================= */

div[data-testid="metric-container"]:hover {

    transform: translateY(-5px);

    border: 1px solid #38bdf8;

    box-shadow:
        0px 8px 30px rgba(56,189,248,0.35);
}

/* =========================================================
METRIC LABELS
========================================================= */

div[data-testid="metric-container"] label {

    color: #cbd5e1 !important;

    font-size: 15px !important;
}

/* =========================================================
METRIC VALUES
========================================================= */

div[data-testid="metric-container"] div {

    color: white !important;
}

/* =========================================================
DATAFRAMES
========================================================= */

[data-testid="stDataFrame"] {

    border-radius: 18px;

    overflow: hidden;

    border: 1px solid #334155;

    box-shadow:
        0px 4px 20px rgba(0,0,0,0.4);
}

/* =========================================================
TABLE HEADER
========================================================= */

thead tr th {

    background-color: #0f172a !important;

    color: #38bdf8 !important;

    font-size: 15px !important;

    font-weight: 700 !important;
}

/* =========================================================
TABLE ROWS
========================================================= */

tbody tr {

    background-color: #1e293b !important;

    color: white !important;
}

/* =========================================================
SUCCESS BOX
========================================================= */

.stSuccess {

    background-color: rgba(16,185,129,0.15) !important;

    border: 1px solid #10b981 !important;

    border-radius: 14px !important;

    color: white !important;
}

/* =========================================================
WARNING BOX
========================================================= */

.stWarning {

    background-color: rgba(245,158,11,0.15) !important;

    border: 1px solid #f59e0b !important;

    border-radius: 14px !important;

    color: white !important;
}

/* =========================================================
ERROR BOX
========================================================= */

.stError {

    background-color: rgba(239,68,68,0.15) !important;

    border: 1px solid #ef4444 !important;

    border-radius: 14px !important;

    color: white !important;
}

/* =========================================================
INFO BOX
========================================================= */

.stInfo {

    background-color: rgba(59,130,246,0.15) !important;

    border: 1px solid #3b82f6 !important;

    border-radius: 14px !important;

    color: white !important;
}

/* =========================================================
FILE UPLOADER
========================================================= */

[data-testid="stFileUploader"] {

    border: 2px dashed #38bdf8 !important;

    border-radius: 16px !important;

    padding: 20px !important;

    background-color: rgba(15,23,42,0.75);
}

/* =========================================================
UPLOAD TEXT
========================================================= */

[data-testid="stFileUploader"] * {

    color: white !important;
}

/* =========================================================
HORIZONTAL LINE
========================================================= */

hr {

    border: 1px solid #334155;
}

/* =========================================================
SCROLLBAR
========================================================= */

::-webkit-scrollbar {

    width: 10px;
}

::-webkit-scrollbar-track {

    background: #0f172a;
}

::-webkit-scrollbar-thumb {

    background: #38bdf8;

    border-radius: 10px;
}


/* =========================================================
ANIMATED GLOW EFFECT
========================================================= */

@keyframes glow {

    0% {

        box-shadow:
            0 0 5px #38bdf8;
    }

    50% {

        box-shadow:
            0 0 20px #38bdf8;
    }

    100% {

        box-shadow:
            0 0 5px #38bdf8;
    }
}

/* =========================================================
CARD GLOW
========================================================= */

div[data-testid="metric-container"] {

    animation: glow 4s infinite;
}
            
/* ============================= */
/* METRIC VALUE TEXT FIX */
/* ============================= */

[data-testid="stMetricValue"] {
    color: #ffffff !important;
    font-size: 42px !important;
    font-weight: 700 !important;
    text-shadow: 0px 0px 12px rgba(0, 170, 255, 0.8);
}

/* Metric labels */

[data-testid="stMetricLabel"] {
    color: #d9e6ff !important;
    font-size: 18px !important;
    font-weight: 600 !important;
}

/* Metric cards */

[data-testid="metric-container"] {
    background: rgba(10, 25, 60, 0.75) !important;
    border: 1px solid rgba(0, 180, 255, 0.25) !important;
    padding: 20px !important;
    border-radius: 18px !important;
    box-shadow: 0 0 20px rgba(0, 140, 255, 0.15);
}

</style>
""", unsafe_allow_html=True)
# ---------------------------------
# LOGIN SYSTEM
# ---------------------------------

if not st.session_state.logged_in:

    st.title("RiskPoint GRC Login")

    st.markdown("---")

    username = st.text_input("Username")

    password = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Login"):

        user = db.query(User).filter(
            User.username == username
        ).first()

        if user:

            password_match = bcrypt.checkpw(
                password.encode(),
                user.password.encode()
            )

            if password_match:

                st.session_state.logged_in = True

                st.session_state.role = user.role

                st.session_state.username = user.username

                st.success("Login Successful")

                st.rerun()

            else:

                st.error("Invalid Password")

        else:

            st.error("User Not Found")

    st.stop()

# ---------------------------------
# SIDEBAR
# ---------------------------------

st.sidebar.title("RiskPoint GRC")

st.sidebar.success(
    f"Logged in as: {st.session_state.username}"
)

st.sidebar.info(
    f"Role: {st.session_state.role}"
)

if st.sidebar.button("Logout"):

    st.session_state.logged_in = False

    st.session_state.role = None

    st.session_state.username = None

    st.rerun()

# ---------------------------------
# ROLE-BASED MENUS
# ---------------------------------

if st.session_state.role == "Admin":

    menu_options = [
        "Dashboard",
        "Risk Register",
        "Vendor Risk",
        "DPIA",
        "Compliance",
        "Data Inventory",
        "CAPA Management",
        "Audit Findings",
        "AI Policy Analyzer",
        "Generate Reports",
        "Incident Management"
    ]

elif st.session_state.role == "Auditor":

    menu_options = [
        "Dashboard",
        "Audit Findings",
        "CAPA Management"
    ]

elif st.session_state.role == "Risk Manager":

    menu_options = [
        "Dashboard",
        "Risk Register",
        "Vendor Risk"
    ]

elif st.session_state.role == "DPO":

    menu_options = [
        "Dashboard",
        "DPIA",
        "Data Inventory",
        "Compliance"
    ]

elif st.session_state.role == "Compliance Officer":

    menu_options = [
        "Dashboard",
        "Compliance",
        "Audit Findings"
    ]

else:

    menu_options = ["Dashboard"]

menu = st.sidebar.radio(
    "Navigation",
    menu_options
)

# ---------------------------------
# DASHBOARD PAGE
# ---------------------------------

if menu == "Dashboard":

    st.title("RiskPoint Enterprise GRC Dashboard")

    st.markdown("---")

    all_risks = db.query(Risk).all()

    total_risks = len(all_risks)

    high_risks = len(
        [risk for risk in all_risks if risk.level == "HIGH"]
    )

    critical_risks = len(
        [risk for risk in all_risks if risk.level == "CRITICAL"]
    )

    open_risks = len(
        [risk for risk in all_risks if risk.status == "Open"]
    )

    # ---------------------------------
    # KPI CARDS
    # ---------------------------------

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Risks",
        total_risks
    )

    col2.metric(
        "Open Risks",
        open_risks
    )

    col3.metric(
        "High Risks",
        high_risks
    )

    col4.metric(
        "Critical Risks",
        critical_risks
    )

    st.markdown("---")

    # ---------------------------------
    # RISK TABLE
    # ---------------------------------

    risk_list = []

    for risk in all_risks:

        risk_list.append({
            "Title": risk.title,
            "Likelihood": risk.likelihood,
            "Impact": risk.impact,
            "Score": risk.score,
            "Level": risk.level,
            "Owner": risk.owner,
            "Status": risk.status
        })

    st.subheader("Top Enterprise Risks")

    if risk_list:

        risk_df = pd.DataFrame(
            risk_list
        )

        st.dataframe(
            risk_df,
            use_container_width=True
        )

    else:

        st.info(
            "No risks available."
        )

    st.markdown("---")

    # ---------------------------------
    # RISK DISTRIBUTION PIE CHART
    # ---------------------------------

    risk_levels = []

    for risk in all_risks:

        risk_levels.append(
            risk.level
        )

    if risk_levels:

        risk_chart_df = pd.DataFrame({
            "Risk Level": risk_levels
        })

        risk_chart = px.pie(
            risk_chart_df,
            names="Risk Level",
            title="Enterprise Risk Distribution"
        )

        st.plotly_chart(
            risk_chart,
            use_container_width=True
        )

    st.markdown("---")

    # ---------------------------------
    # ENTERPRISE RISK HEATMAP
    # ---------------------------------

    st.subheader("🔥 Enterprise Risk Heatmap")

    if risk_list:

        heatmap_df = pd.DataFrame(
            risk_list
        )

        heatmap_chart = px.density_heatmap(
            heatmap_df,
            x="Likelihood",
            y="Impact",
            z="Score",
            text_auto=True,
            title="Enterprise Risk Heatmap"
        )

        st.plotly_chart(
            heatmap_chart,
            use_container_width=True
        )

    else:

        st.info(
            "No risk data available for heatmap."
        )

    st.markdown("---")

    # ---------------------------------
    # EXECUTIVE SCORECARD
    # ---------------------------------

    st.subheader(
        "📊 Executive Governance Scorecard"
    )

    vendor_count = len(
        db.query(Vendor).all()
    )

    audit_count = len(
        db.query(AuditFinding).all()
    )

    dpia_count = len(
        db.query(DPIA).all()
    )

    compliance_count = len(
        db.query(ComplianceAssessment).all()
    )

    incident_count = len(
        db.query(Incident).all()
    )

    score_col1, score_col2, score_col3 = st.columns(3)

    score_col1.metric(
        "Vendors",
        vendor_count
    )

    score_col2.metric(
        "Audit Findings",
        audit_count
    )

    score_col3.metric(
        "DPIA Assessments",
        dpia_count
    )

    score_col4, score_col5 = st.columns(2)

    score_col4.metric(
        "Compliance Records",
        compliance_count
    )

    score_col5.metric(
        "Incidents",
        incident_count
    )

    st.markdown("---")

    st.subheader(
        "Privacy Governance Overview"
    )

    st.info("""
    RiskPoint GRC monitors:
    - DPDPA Compliance
    - Vendor Risks
    - Privacy Impact Assessments
    - Audit Findings
    - Enterprise Risk Management
    - Data Governance
    - CAPA Management
    - Incident Management
    """)

# ---------------------------------
# RISK REGISTER PAGE
# ---------------------------------

elif menu == "Risk Register":

    st.title("Risk Register")

    st.subheader(
        "Create New Risk"
    )

    risk_title = st.text_input(
        "Risk Title"
    )

    likelihood = st.slider(
        "Likelihood",
        1,
        5
    )

    impact = st.slider(
        "Impact",
        1,
        5
    )

    owner = st.text_input(
        "Risk Owner"
    )

    status = st.selectbox(
        "Risk Status",
        [
            "Open",
            "In Progress",
            "Mitigated",
            "Closed"
        ]
    )

    risk_score = likelihood * impact

    st.write(
        f"Calculated Risk Score: {risk_score}"
    )

    if risk_score <= 5:

        risk_level = "LOW"

        st.success(
            "Risk Level: LOW"
        )

    elif risk_score <= 10:

        risk_level = "MEDIUM"

        st.warning(
            "Risk Level: MEDIUM"
        )

    elif risk_score <= 15:

        risk_level = "HIGH"

        st.error(
            "Risk Level: HIGH"
        )

    else:

        risk_level = "CRITICAL"

        st.error(
            "Risk Level: CRITICAL"
        )

    if st.button("Save Risk"):

        new_risk = Risk(
            title=risk_title,
            likelihood=likelihood,
            impact=impact,
            score=risk_score,
            level=risk_level,
            owner=owner,
            status=status
        )

        db.add(new_risk)

        db.commit()

        st.success(
            "Risk Saved Successfully"
        )

    st.markdown("---")

    st.subheader(
        "Saved Risks"
    )

    risks = db.query(Risk).all()

    risk_list = []

    for risk in risks:

        risk_list.append({
            "Title": risk.title,
            "Likelihood": risk.likelihood,
            "Impact": risk.impact,
            "Score": risk.score,
            "Level": risk.level,
            "Owner": risk.owner,
            "Status": risk.status
        })

    if risk_list:

        risk_df = pd.DataFrame(
            risk_list
        )

        st.dataframe(
            risk_df,
            use_container_width=True
        )

    else:

        st.info(
            "No risks added yet."
        )

# ---------------------------------
# VENDOR RISK PAGE
# ---------------------------------

elif menu == "Vendor Risk":

    st.title(
        "Vendor Risk Management"
    )

    st.subheader(
        "Add Vendor"
    )

    vendor_name = st.text_input(
        "Vendor Name"
    )

    vendor_access = st.selectbox(
        "Data Access Level",
        [
            "Low",
            "Medium",
            "High",
            "Critical"
        ]
    )

    compliance_status = st.selectbox(
        "Compliance Status",
        [
            "Compliant",
            "Partially Compliant",
            "Non-Compliant"
        ]
    )

    if (
        vendor_access == "Critical"
        or compliance_status == "Non-Compliant"
    ):

        vendor_risk = "HIGH"

    elif vendor_access == "High":

        vendor_risk = "MEDIUM"

    else:

        vendor_risk = "LOW"

    st.write(
        f"Vendor Risk Level: {vendor_risk}"
    )

    if st.button(
        "Save Vendor"
    ):

        new_vendor = Vendor(
            vendor_name=vendor_name,
            access_level=vendor_access,
            compliance_status=compliance_status,
            vendor_risk=vendor_risk
        )

        db.add(new_vendor)

        db.commit()

        st.success(
            "Vendor Saved Successfully"
        )

    st.markdown("---")

    st.subheader(
        "Saved Vendors"
    )

    vendors = db.query(Vendor).all()

    vendor_list = []

    for vendor in vendors:

        vendor_list.append({
            "Vendor": vendor.vendor_name,
            "Access Level": vendor.access_level,
            "Compliance": vendor.compliance_status,
            "Risk Level": vendor.vendor_risk
        })

    if vendor_list:

        vendor_df = pd.DataFrame(
            vendor_list
        )

        st.dataframe(
            vendor_df,
            use_container_width=True
        )

    else:

        st.info(
            "No vendors added yet."
        )

# ---------------------------------
# DPIA PAGE
# ---------------------------------

elif menu == "DPIA":

    st.title(
        "Privacy Impact Assessment (DPIA)"
    )

    st.subheader(
        "Create DPIA Assessment"
    )

    project_name = st.text_input(
        "Project Name"
    )

    business_purpose = st.text_area(
        "Business Purpose"
    )

    sensitive_data = st.checkbox(
        "Processes Sensitive Personal Data"
    )

    children_data = st.checkbox(
        "Processes Children Data"
    )

    cross_border = st.checkbox(
        "Cross-Border Data Transfer"
    )

    score = 0

    if sensitive_data:
        score += 5

    if children_data:
        score += 5

    if cross_border:
        score += 5

    st.write(
        f"Privacy Risk Score: {score}"
    )

    if score <= 5:

        risk_level = "LOW"

        st.success(
            "Low Privacy Risk"
        )

    elif score <= 10:

        risk_level = "MEDIUM"

        st.warning(
            "Medium Privacy Risk"
        )

    else:

        risk_level = "HIGH"

        st.error(
            "High Privacy Risk"
        )

    if st.button(
        "Save DPIA Assessment"
    ):

        new_dpia = DPIA(
            project_name=project_name,
            sensitive_data=str(
                sensitive_data
            ),
            children_data=str(
                children_data
            ),
            cross_border_transfer=str(
                cross_border
            ),
            business_purpose=business_purpose,
            risk_score=score,
            risk_level=risk_level
        )

        db.add(new_dpia)

        db.commit()

        st.success(
            "DPIA Assessment Saved Successfully"
        )

# ---------------------------------
# COMPLIANCE PAGE
# ---------------------------------

elif menu == "Compliance":

    st.title(
        "Compliance Mapping & Assessment"
    )

    framework = st.selectbox(
        "Framework",
        [
            "DPDPA",
            "GDPR",
            "ISO 27001",
            "NIST",
            "SOC2",
            "PCI-DSS"
        ]
    )

    control_name = st.text_input(
        "Control Name"
    )

    implementation_status = st.selectbox(
        "Implementation Status",
        [
            "Implemented",
            "Partially Implemented",
            "Not Implemented"
        ]
    )

    evidence = st.text_area(
        "Implementation Evidence"
    )

    if (
        implementation_status
        == "Implemented"
    ):

        compliance_score = 100

    elif (
        implementation_status
        == "Partially Implemented"
    ):

        compliance_score = 50

    else:

        compliance_score = 0

    st.write(
        f"Compliance Score: {compliance_score}%"
    )

    if st.button(
        "Save Compliance Assessment"
    ):

        new_assessment = ComplianceAssessment(
            framework=framework,
            control_name=control_name,
            implementation_status=implementation_status,
            evidence=evidence,
            compliance_score=compliance_score
        )

        db.add(new_assessment)

        db.commit()

        st.success(
            "Compliance Assessment Saved Successfully"
        )

# ---------------------------------
# DATA INVENTORY PAGE
# ---------------------------------

elif menu == "Data Inventory":

    st.title(
        "Data Inventory & Classification"
    )

    data_asset = st.text_input(
        "Data Asset Name"
    )

    data_owner = st.text_input(
        "Data Owner"
    )

    storage_location = st.text_input(
        "Storage Location"
    )

    retention_period = st.selectbox(
        "Retention Period",
        [
            "30 Days",
            "90 Days",
            "1 Year",
            "3 Years",
            "5 Years",
            "Permanent"
        ]
    )

    classification = st.selectbox(
        "Data Classification",
        [
            "Public",
            "Internal",
            "Confidential",
            "Sensitive Personal Data"
        ]
    )

    if st.button(
        "Save Data Asset"
    ):

        new_asset = DataInventory(
            data_asset=data_asset,
            data_owner=data_owner,
            storage_location=storage_location,
            retention_period=retention_period,
            classification=classification
        )

        db.add(new_asset)

        db.commit()

        st.success(
            "Data Asset Saved Successfully"
        )

# ---------------------------------
# CAPA MANAGEMENT PAGE
# ---------------------------------

elif menu == "CAPA Management":

    st.title(
        "Corrective & Preventive Actions (CAPA)"
    )

    issue_title = st.text_input(
        "Issue Title"
    )

    corrective_action = st.text_area(
        "Corrective Action"
    )

    owner = st.text_input(
        "Action Owner"
    )

    due_date = st.date_input(
        "Due Date"
    )

    status = st.selectbox(
        "Action Status",
        [
            "Open",
            "In Progress",
            "Completed",
            "Closed"
        ]
    )

    if st.button(
        "Save CAPA Action"
    ):

        new_capa = CAPA(
            issue_title=issue_title,
            corrective_action=corrective_action,
            owner=owner,
            due_date=str(due_date),
            status=status
        )

        db.add(new_capa)

        db.commit()

        st.success(
            "CAPA Action Saved Successfully"
        )

# ---------------------------------
# AI POLICY ANALYZER PAGE
# ---------------------------------

elif menu == "AI Policy Analyzer":

    st.title(
        "🤖 AI Policy Analyzer"
    )

    st.subheader(
        "Upload Privacy Policy or Governance Policy"
    )

    uploaded_file = st.file_uploader(
        "Upload Policy File",
        type=["txt"]
    )

    if uploaded_file:

        policy_text = uploaded_file.read().decode()

        result = analyze_policy(
            policy_text
        )

        st.markdown("---")

        st.subheader(
            "AI Analysis Results"
        )

        col1, col2 = st.columns(2)

        col1.metric(
            "Compliance Score",
            f"{result['score']}%"
        )

        col2.metric(
            "Risk Level",
            result["risk_level"]
        )

        st.markdown("---")

        st.subheader(
            "Missing Compliance Clauses"
        )

        if result["missing_items"]:

            for item in result["missing_items"]:

                st.warning(
                    f"Missing Clause Detected: {item}"
                )

        else:

            st.success(
                "No missing compliance clauses detected"
            )

        st.markdown("---")

        st.subheader(
            "AI Governance Recommendation"
        )

        if result["risk_level"] == "HIGH":

            st.error("""
            High compliance risk detected.
            Immediate policy remediation recommended.
            Add missing governance controls urgently.
            """)

        elif result["risk_level"] == "MEDIUM":

            st.warning("""
            Medium compliance risk detected.
            Policy improvements are recommended.
            """)

        else:

            st.success("""
            Policy appears reasonably compliant.
            Continue periodic governance reviews.
            """)

# ---------------------------------
# PDF REPORT GENERATOR PAGE
# ---------------------------------

elif menu == "Generate Reports":

    st.title(
        "📄 Enterprise PDF Report Generator"
    )

    st.markdown("""
    Generate enterprise governance and compliance reports.
    """)

    if st.button(
        "Generate Enterprise Report"
    ):

        report_data = []

        risks = db.query(Risk).all()

        report_data.append(
            f"Total Risks: {len(risks)}"
        )

        vendors = db.query(Vendor).all()

        report_data.append(
            f"Total Vendors: {len(vendors)}"
        )

        findings = db.query(
            AuditFinding
        ).all()

        report_data.append(
            f"Audit Findings: {len(findings)}"
        )

        dpia_records = db.query(
            DPIA
        ).all()

        report_data.append(
            f"DPIA Assessments: {len(dpia_records)}"
        )

        compliance_records = db.query(
            ComplianceAssessment
        ).all()

        report_data.append(
            f"Compliance Assessments: {len(compliance_records)}"
        )

        incident_records = db.query(
            Incident
        ).all()

        report_data.append(
            f"Incidents: {len(incident_records)}"
        )

        pdf_path = generate_pdf_report(
            report_data
        )

        st.success(
            "PDF Report Generated Successfully"
        )

        with open(pdf_path, "rb") as file:

            st.download_button(
                label="Download PDF Report",
                data=file,
                file_name="RiskPoint_GRC_Report.pdf",
                mime="application/pdf"
            )

# ---------------------------------
# INCIDENT MANAGEMENT PAGE
# ---------------------------------

elif menu == "Incident Management":

    st.title(
        "🚨 Incident Management"
    )

    st.subheader(
        "Create Security Incident"
    )

    incident_title = st.text_input(
        "Incident Title"
    )

    incident_type = st.selectbox(
        "Incident Type",
        [
            "Data Breach",
            "Phishing",
            "Unauthorized Access",
            "Malware",
            "Vendor Incident",
            "Insider Threat"
        ]
    )

    severity = st.selectbox(
        "Severity",
        [
            "Low",
            "Medium",
            "High",
            "Critical"
        ]
    )

    affected_system = st.text_input(
        "Affected System"
    )

    status = st.selectbox(
        "Incident Status",
        [
            "Open",
            "Investigating",
            "Mitigated",
            "Closed"
        ]
    )

    if st.button(
        "Save Incident"
    ):

        new_incident = Incident(
            incident_title=incident_title,
            incident_type=incident_type,
            severity=severity,
            affected_system=affected_system,
            status=status
        )

        db.add(new_incident)

        db.commit()

        st.success(
            "Incident Saved Successfully"
        )

    st.markdown("---")

    st.subheader(
        "Incident Register"
    )

    incidents = db.query(
        Incident
    ).all()

    incident_list = []

    for incident in incidents:

        incident_list.append({
            "Title": incident.incident_title,
            "Type": incident.incident_type,
            "Severity": incident.severity,
            "Affected System": incident.affected_system,
            "Status": incident.status
        })

    if incident_list:

        incident_df = pd.DataFrame(
            incident_list
        )

        st.dataframe(
            incident_df,
            use_container_width=True
        )

    else:

        st.info(
            "No incidents reported yet."
        )

# ---------------------------------
# AUDIT FINDINGS PAGE
# ---------------------------------

elif menu == "Audit Findings":

    st.title(
        "Audit Findings Management"
    )

    finding = st.text_input(
        "Finding Title"
    )

    severity = st.selectbox(
        "Severity",
        [
            "Low",
            "Medium",
            "High",
            "Critical"
        ]
    )

    owner = st.text_input(
        "Finding Owner"
    )

    status = st.selectbox(
        "Finding Status",
        [
            "Open",
            "In Progress",
            "Resolved",
            "Closed"
        ]
    )

    due_date = st.date_input(
        "Due Date"
    )

    if st.button(
        "Save Finding"
    ):

        new_finding = AuditFinding(
            finding_title=finding,
            severity=severity,
            owner=owner,
            status=status,
            due_date=str(due_date)
        )

        db.add(new_finding)

        db.commit()

        st.success(
            "Audit Finding Saved Successfully"
        )

    st.markdown("---")

    st.subheader(
        "Saved Audit Findings"
    )

    findings = db.query(
        AuditFinding
    ).all()

    finding_list = []

    for item in findings:

        finding_list.append({
            "Finding": item.finding_title,
            "Severity": item.severity,
            "Owner": item.owner,
            "Status": item.status,
            "Due Date": item.due_date
        })

    if finding_list:

        finding_df = pd.DataFrame(
            finding_list
        )

        st.dataframe(
            finding_df,
            use_container_width=True
        )

    else:

        st.info(
            "No audit findings added yet."
        )