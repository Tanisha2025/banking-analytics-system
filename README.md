# Banking Analytics System

> A full-stack banking application built with MySQL, Python, and a data science layer — going beyond basic CRUD to deliver real business insights through customer segmentation, behavioural analysis, and transaction anomaly detection.

---

## Overview

Most student banking projects stop at create, read, update, delete. This one doesn't.

The system is built in four layers — a production-style MySQL database with triggers and stored procedures, a desktop GUI dashboard, a CLI backend interface, and a dedicated data science module that mines the same database to answer real business questions: which branches are underperforming, which customers are high-value, and which transactions look suspicious.

---

## Project Structure

```
banking-analytics-system/
├── mysql_project.sql       ← Database schema, triggers, stored procedures, seed data
├── main.py                 ← CLI interface — full CRUD operations
├── banking_gui.py          ← Desktop GUI — live dashboard, charts, account management
├── banking_analysis.py     ← Data science layer — EDA, K-Means, anomaly detection
├── screenshots/            ← GUI and chart screenshots
└── README.md
```

---

## Tech Stack

| Layer | Tools |
|---|---|
| Database | MySQL 8.0 |
| Backend | Python 3.x, mysql-connector-python |
| Desktop GUI | Tkinter, Matplotlib |
| Data Science | Pandas, NumPy, Seaborn, Scikit-learn |

---

## Features

### Database Layer — `mysql_project.sql`
- Normalized 4-table schema: Customers, Accounts, Transactions, Branches
- Foreign key constraints with full referential integrity
- Trigger: automatically updates account balance on every transaction INSERT
- Stored procedures: `deposit_money()` and `withdraw_money()` with insufficient-balance validation
- Seed data: 15 customers, 5 branches, 29 transactions

### GUI Application — `banking_gui.py`
- Object-oriented design — single `BankingAnalyticsDashboard` class
- Live KPI cards: total customers, active accounts, total AUM, today's transactions
- Embedded Matplotlib charts: branch-wise balance comparison, deposit vs withdrawal breakdown
- Treeview tables for transaction history and full account overview

### CLI Application — `main.py`
- Menu-driven interface for complete CRUD operations
- Deposit and withdrawal routed through stored procedures — balance validation at database level
- Structured error handling throughout

### Data Science Layer — `banking_analysis.py`

| Analysis | Technique | Key Finding |
|---|---|---|
| Branch performance | Aggregation + bar charts | Hyderabad leads total AUM at ₹3.65L |
| Transaction health | Time-series analysis | Net cash inflow of ₹1.21L in December 2025 |
| Customer behaviour | Feature engineering + scatter plots | 3 high-value customers identified above ₹1.12L balance |
| Customer segmentation | K-Means clustering (silhouette-optimised, k=6) | Segments: Premium Savers, Active Traders, Dormant Accounts |
| Anomaly detection | Mean + 2σ threshold + multi-withdrawal rule | 1 suspicious transaction flagged at ₹40,000 |

---

## Screenshots

| GUI Dashboard | Branch Performance | Customer Segmentation |
|---|---|---|
| ![dashboard](screenshots/dashboard.png) | ![branch](screenshots/fig1_branch_performance.png) | ![segments](screenshots/fig4_segmentation.png) |

| Transaction Patterns | Customer Behaviour | Anomaly Detection |
|---|---|---|
| ![txn](screenshots/fig2_transaction_patterns.png) | ![cust](screenshots/fig3_customer_behaviour.png) | ![anomaly](screenshots/fig5_anomaly.png) |

---

## Setup & Installation

**Prerequisites:** Python 3.7+, MySQL Server via XAMPP or WAMP

```bash
# Step 1 — Install dependencies
pip install mysql-connector-python matplotlib pandas numpy seaborn scikit-learn pillow

# Step 2 — Run the SQL file in MySQL Workbench
# Opens banking_system database with all tables, procedures, and seed data

# Step 3 — Update credentials in banking_gui.py and main.py
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",          # your MySQL password
    database="banking_system"
)

# Step 4 — Run the GUI dashboard
python banking_gui.py

# Step 5 — Run the CLI interface
python main.py

# Step 6 — Run the data science analysis (outputs 5 chart PNGs)
python banking_analysis.py
```

---

## What This Project Demonstrates

- Relational database design with normalization, constraints, triggers, and stored procedures
- Full-stack Python development — from database layer to desktop GUI
- Object-oriented application architecture
- Data analysis and feature engineering on transactional data
- Unsupervised machine learning — K-Means clustering with silhouette score optimization
- Statistical anomaly detection using z-score thresholding and rule-based flagging
- End-to-end project structure suitable for production extension

---

## Planned Improvements

- [ ] Streamlit web dashboard to replace desktop GUI
- [ ] ARIMA-based balance and transaction forecasting
- [ ] JWT authentication for multi-user access
- [ ] PDF report export from the analysis layer
- [ ] REST API with FastAPI for mobile integration
- [ ] Cloud deployment on AWS or Azure

---

## Contact

**Tanisha Garg** — Data Science Student

tanishagarg863@gmail.com · [LinkedIn](https://www.linkedin.com/in/tanisha-garg-a88930314) · [GitHub](https://github.com/Tanisha2025)