# RiskPoint GRC – Enterprise Governance, Risk & Compliance Platform

## Overview

RiskPoint GRC is an enterprise-inspired Governance, Risk & Compliance (GRC) platform designed to centralize risk management, compliance monitoring, audit governance, privacy assessments, vendor risk management, incident management, and AI-driven policy analysis.

The platform is inspired by industry-leading GRC solutions such as RSA Archer and demonstrates how organizations can manage governance workflows through a unified dashboard-driven system.

---

## Key Features

### Governance & Risk Management

* Enterprise Risk Register
* Risk Scoring and Classification
* Risk Ownership Tracking
* Risk Dashboard & Visualizations
* Risk Heatmap Analytics

### Compliance Management

* Compliance Assessments
* Framework Mapping
* Compliance Scoring
* Evidence Management
* Compliance Monitoring Dashboard

### Audit Management

* Audit Findings Tracking
* Severity Classification
* Audit Status Monitoring
* Remediation Tracking

### Vendor Risk Management

* Vendor Inventory
* Vendor Risk Assessment
* Compliance Status Monitoring
* Third-Party Risk Governance

### Privacy Governance

* DPIA (Data Protection Impact Assessment)
* Data Inventory Management
* Privacy Risk Evaluation
* Data Classification Tracking

### Incident Management

* Incident Recording
* Severity Classification
* Incident Tracking
* Incident Status Monitoring

### CAPA Management

* Corrective Action Tracking
* Preventive Action Tracking
* Ownership Assignment
* Due Date Monitoring

### AI Policy Analyzer

* Upload Governance Policies
* Compliance Gap Analysis
* Missing Clause Identification
* Compliance Score Generation
* Governance Recommendations

### Executive Dashboard

* Governance Metrics
* Risk Analytics
* Compliance Analytics
* Incident Statistics
* Enterprise Governance Visibility

### Role-Based Access Control (RBAC)

* Admin Role
* Auditor Role

---

## Technologies Used

* Python
* Streamlit
* SQLAlchemy
* SQLite
* Pandas
* Plotly
* bcrypt

---

## Project Architecture

RiskPoint GRC follows a modular architecture:

```text
RiskPoint-GRC/
│
├── app/
│   └── main.py
│
├── database/
│   ├── db.py
│   └── models.py
│
├── ai_engine/
│   └── policy_analyzer.py
│
├── utils/
│   └── pdf_generator.py
│
├── sample_policies/
│
├── reports/
│
└── README.md
```

---

## Running the Project

### Clone Repository

```bash
git clone https://github.com/USERNAME/RiskPoint-GRC.git
cd RiskPoint-GRC
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Start Application

```bash
python3 -m streamlit run app/main.py
```

---

## Default Credentials

### Admin

Username:

```text
admin
```

Password:

```text
admin123
```

### Auditor

Username:

```text
auditor
```

Password:

```text
auditor123
```

---

## Sample Modules Demonstrated

* Risk Register
* Vendor Risk Management
* DPIA Assessments
* Compliance Monitoring
* Audit Findings
* CAPA Management
* Incident Management
* Data Inventory
* AI Policy Analyzer
* Governance Dashboard

---

## Enterprise Use Cases

RiskPoint GRC can be used to demonstrate:

* Enterprise Risk Management (ERM)
* Governance Workflows
* Privacy Governance
* DPDPA Compliance Concepts
* Vendor Risk Governance
* Audit Governance
* Compliance Monitoring
* Incident Governance
* Executive Reporting

---

## Future Enhancements

* Multi-user Enterprise RBAC
* Workflow Automation
* Email Notifications
* Control Library Management
* Regulatory Mapping
* Risk Trend Forecasting
* Advanced AI Governance Analysis
* Enterprise Reporting Suite

---

## Project Inspiration

This platform is inspired by enterprise GRC workflows commonly seen in solutions such as RSA Archer, ServiceNow GRC, OneTrust, and MetricStream.

---

## Author

Harsh Mehta

MBA (IT Business Management)
Symbiosis Centre for Information Technology (SCIT)

RiskPoint GRC – Enterprise Governance, Risk & Compliance Platform
