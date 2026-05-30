from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()

# ---------------------------------
# RISK TABLE
# ---------------------------------

class Risk(Base):

    __tablename__ = "risks"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String)

    likelihood = Column(Integer)

    impact = Column(Integer)

    score = Column(Integer)

    level = Column(String)

    owner = Column(String)

    status = Column(String)

# ---------------------------------
# VENDOR TABLE
# ---------------------------------

class Vendor(Base):

    __tablename__ = "vendors"

    id = Column(Integer, primary_key=True, index=True)

    vendor_name = Column(String)

    access_level = Column(String)

    compliance_status = Column(String)

    vendor_risk = Column(String)

# ---------------------------------
# AUDIT FINDINGS TABLE
# ---------------------------------

class AuditFinding(Base):

    __tablename__ = "audit_findings"

    id = Column(Integer, primary_key=True, index=True)

    finding_title = Column(String)

    severity = Column(String)

    owner = Column(String)

    status = Column(String)

    due_date = Column(String)

# ---------------------------------
# DPIA TABLE
# ---------------------------------

class DPIA(Base):

    __tablename__ = "dpia_assessments"

    id = Column(Integer, primary_key=True, index=True)

    project_name = Column(String)

    sensitive_data = Column(String)

    children_data = Column(String)

    cross_border_transfer = Column(String)

    business_purpose = Column(String)

    risk_score = Column(Integer)

    risk_level = Column(String)

# ---------------------------------
# DATA INVENTORY TABLE
# ---------------------------------

class DataInventory(Base):

    __tablename__ = "data_inventory"

    id = Column(Integer, primary_key=True, index=True)

    data_asset = Column(String)

    data_owner = Column(String)

    storage_location = Column(String)

    retention_period = Column(String)

    classification = Column(String)

# ---------------------------------
# COMPLIANCE ASSESSMENT TABLE
# ---------------------------------

class ComplianceAssessment(Base):

    __tablename__ = "compliance_assessments"

    id = Column(Integer, primary_key=True, index=True)

    framework = Column(String)

    control_name = Column(String)

    implementation_status = Column(String)

    evidence = Column(String)

    compliance_score = Column(Integer)

# ---------------------------------
# CAPA MANAGEMENT TABLE
# ---------------------------------

class CAPA(Base):

    __tablename__ = "capa_management"

    id = Column(Integer, primary_key=True, index=True)

    issue_title = Column(String)

    corrective_action = Column(String)

    owner = Column(String)

    due_date = Column(String)

    status = Column(String)

# ---------------------------------
# USERS TABLE
# ---------------------------------

class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    username = Column(String, unique=True)

    password = Column(String)

    role = Column(String)

# ---------------------------------
# POLICY ANALYZER TABLE
# ---------------------------------

class PolicyAnalysis(Base):

    __tablename__ = "policy_analysis"

    id = Column(Integer, primary_key=True, index=True)

    policy_name = Column(String)

    framework = Column(String)

    missing_clauses = Column(String)

    risk_level = Column(String)

    compliance_score = Column(Integer)

# ---------------------------------
# INCIDENT MANAGEMENT TABLE
# ---------------------------------

class Incident(Base):

    __tablename__ = "incidents"

    id = Column(Integer, primary_key=True, index=True)

    incident_title = Column(String)

    incident_type = Column(String)

    severity = Column(String)

    affected_system = Column(String)

    status = Column(String)

# ---------------------------------
# THIRD PARTY ASSESSMENT TABLE
# ---------------------------------

class ThirdPartyAssessment(Base):

    __tablename__ = "third_party_assessments"

    id = Column(Integer, primary_key=True, index=True)

    vendor_name = Column(String)

    assessment_score = Column(Integer)

    risk_rating = Column(String)

    review_status = Column(String)

# ---------------------------------
# GOVERNANCE TASK TABLE
# ---------------------------------

class GovernanceTask(Base):

    __tablename__ = "governance_tasks"

    id = Column(Integer, primary_key=True, index=True)

    task_name = Column(String)

    assigned_to = Column(String)

    due_date = Column(String)

    priority = Column(String)

    status = Column(String)