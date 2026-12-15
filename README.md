# Telecom Churn Analytics Pipeline

## Project Overview

This project is an end-to-end Telecom Churn Analytics Pipeline built using Python, PySpark, Apache Airflow, SQL Server, Streamlit, and GitHub.

The goal of the project is to analyze telecom customer behavior, identify churn patterns, generate business insights, automate ETL workflows, and visualize KPIs through an interactive dashboard.

---

## Architecture

```text
Telecom Dataset (CSV)
          ↓
Python Ingestion
          ↓
PySpark Transformation
          ↓
Processed Data
          ↓
Apache Airflow ETL Pipeline
          ↓
SQL Server
          ↓
Streamlit Dashboard
```

---

## Technologies Used

- Python
- Pandas
- PySpark
- SQL Server
- Apache Airflow
- Streamlit
- SQLAlchemy
- PyODBC
- Git & GitHub
- WSL (Linux)

---

## Project Structure

```text
telecom-churn-analytics
│
├── airflow/
│   └── telecom_etl_dag.py
│
├── dashboard/
│   └── app.py
│
├── data/
│   ├── raw/
│   ├── processed/
│   ├── analytics/
│   └── pyspark_output/
│
├── src/
│   ├── ingest.py
│   ├── analysis.py
│   ├── pyspark_churn_analysis.py
│   └── load_to_sql.py
│
├── outputs/
│   └── model.pkl
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Features

### Data Ingestion
- Reads telecom customer dataset
- Performs initial validation
- Generates data quality statistics

### Data Transformation
- Cleans data using PySpark
- Creates derived business metrics
- Generates processed datasets

### Analytics
- Customer churn analysis
- Revenue analysis
- Usage category analysis
- Customer service analysis

### Airflow Automation
- Automated ETL workflow
- Scheduled execution
- Dependency management

### SQL Server Integration
- Loads processed data into SQL Server
- Enables database-driven analytics

### Streamlit Dashboard
- KPI reporting
- Churn analysis visualization
- Revenue insights
- Customer usage trends

---

## Setup Instructions

### Clone Repository

```bash
git clone <repository-url>
cd telecom-churn-analytics
```

### Create Virtual Environment

```bash
python -m venv telecom_env
```

### Activate Environment

Windows:

```bash
telecom_env\Scripts\activate
```

Linux / WSL:

```bash
source telecom_env/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Streamlit Dashboard

```bash
streamlit run dashboard/app.py
```

---

## Run Airflow DAG

```bash
airflow standalone
```

Open:

```text
http://localhost:8080
```

Trigger:

```text
telecom_churn_etl
```

---

## Author

Data Engineer / Data Analyst Portfolio Project

Built for hands-on practice in Python, PySpark, SQL Server, Apache Airflow, and Streamlit.