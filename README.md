# E-Commerce Omnichannel Data Integrator

## Business Problem
The company operated with siloed data: wholesale costs were tracked in one system (System A), while retail sales and revenue were tracked in another (System B). This fragmentation made it impossible to calculate real-time net profit margins and required heavy manual reconciliation.

## Solution Architecture
This project is an automated enterprise ETL/ELT pipeline that extracts data from multiple external channels, centralizes it into a PostgreSQL data warehouse, and calculates live profit margins.

* **Data Orchestration:** A Python-based automation worker continuously triggers the pipeline on a scheduled loop.
* **Dual Extraction:** Connects to external REST APIs to pull wholesale supplier costs and simulates live retail storefront webhook events.
* **Data Warehousing (PostgreSQL):** Raw data is loaded into a containerized PostgreSQL server (running via Docker) structured with relational tables (`supplier_costs`, `amazon_sales`).
* **Data Transformation (SQL):** Heavy transformation logic is offloaded to the database engine. SQL `INNER JOIN` queries match records on foreign keys (`product_id`) to dynamically calculate net profit.
* **Business Intelligence:** A Power BI dashboard is connected to the PostgreSQL server via **DirectQuery**, ensuring the CEO and Supply Chain Managers see live, second-by-second margin updates without manual refreshes.

## Tech Stack
* **Database:** PostgreSQL (Dockerized)
* **Backend Pipeline:** Python (`psycopg2`, `requests`, `subprocess`)
* **Analytics/BI:** Power BI Desktop (DirectQuery), DAX
* **Data Format:** JSON / REST API

## Repository Contents
* `db_test.py`: Verifies database connection credentials.
* `init_db.py`: Executes DDL to build the relational schema.
* `fetch_and_load.py`: The core ETL script handling API extraction and database insertion.
* `calculate_profit.py`: Executes the SQL transformation to generate the financial ledger.
* `automate_pipeline.py`: The orchestrator that schedules and runs the pipeline continuously.
* `Omnichannel_Profit_Ledger.pbix`: The live Power BI dashboard file.
* `requirements.txt`: Python environment dependencies.