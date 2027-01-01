# Karthikeyan-K-S – Backend & Data Engineering

## About My Role

I am working as the **Team Lead and Backend/Data Engineering Lead** for **FinOpsFlow – Cloud Cost Intelligence & Unit Economics Engine**.

My main responsibility is to develop the backend components, handle cloud billing data processing, implement FOCUS 1.0 normalization, and integrate the different modules into a working system.

Along with development, I coordinate the team, assign tasks, review code, manage GitHub branches, and ensure that the project progresses according to the weekly plan.

## My Responsibilities

### 1. Cloud Billing Data Ingestion
- Develop Python scripts to process AWS and Azure billing data.
- Read and handle raw billing files.
- Organize incoming data for further processing.
- Handle basic data validation and error checking.

### 2. FOCUS 1.0 Data Normalization
- Implement the FOCUS 1.0 normalization process using Python and PyArrow.
- Convert provider-specific billing records into a standardized format.
- Map source billing fields to the required FOCUS fields.
- Validate normalized records and maintain data consistency.

### 3. Data Storage and Processing
- Store processed billing data in Parquet format.
- Use DuckDB to query and analyze billing data.
- Support SQL-based data transformations and aggregations.
- Maintain the raw and processed data structure.

### 4. Backend API Development
- Develop backend services using Python and FastAPI.
- Create APIs to provide processed cloud cost information.
- Integrate analytics and unit economics results with the backend.

**Planned API endpoints:**
- `GET /api/summary`
- `GET /api/costs`
- `GET /api/providers`
- `GET /api/unit-economics`
- `GET /api/anomalies`

### 5. Integration and Testing
- Integrate ingestion, normalization, analytics, and anomaly detection modules.
- Test API responses and data accuracy.
- Identify and fix integration issues.
- Support the connection between the backend and Power BI dashboard.

### 6. Team Coordination
- Assign and monitor weekly tasks.
- Maintain the GitHub repository and branch workflow.
- Review team members' code before merging.
- Track project progress and coordinate integration.
- Ensure that the final implementation works as a complete system.

## Technology Stack

| Area | Technologies |
|---|---|
| Programming | Python |
| Backend | FastAPI |
| Data Processing | PyArrow |
| Data Storage | Parquet |
| Query Engine | DuckDB |
| Data Transformation | SQL, dbt |
| Dashboard | Power BI |
| Version Control | Git, GitHub |

## Team Branch Structure

The project uses separate branches for individual development.

| Branch | Responsibility |
|---|---|
| `main` | Stable integrated project |
| `Karthikeyan-K-S` | Backend and Data Engineering |
| `vaiya-shravani` | FinOps and Business Analytics |
| `yogesh` | SQL and Power BI Dashboard |

Each team member works on their own branch. Changes are reviewed before being merged into the `main` branch.

## Weekly Development Plan

### Week 1 – Foundation and Data Ingestion
- Set up the backend project structure.
- Collect sample AWS and Azure billing files.
- Develop initial Python ingestion scripts.
- Set up the data storage structure.
- Configure the initial DuckDB database.

### Week 2 – FOCUS Normalization
- Implement FOCUS 1.0 normalization.
- Map provider-specific billing fields.
- Validate data types and required fields.
- Generate standardized Parquet files.
- Connect normalized data with DuckDB.

### Week 3 – Backend and Unit Economics
- Develop FastAPI endpoints.
- Integrate SQL-based cost calculations.
- Provide APIs for cloud cost summaries and provider comparisons.
- Integrate unit economics calculations.

#### Week 3 local API

From the repository root, run the following in PowerShell with Python 3.12.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m uvicorn src.api:app --host 127.0.0.1 --port 8000
```

Open the [dashboard preview](http://127.0.0.1:8000/) or [interactive API docs](http://127.0.0.1:8000/docs).
DuckDB reads `data/processed/focusdata_normalized.parquet` directly. No dbt database or external service is required.

| GET route | Result |
|---|---|
| `/api/summary` | Record count, first and last charge dates, billed, effective and list costs |
| `/api/costs` | Set `group_by` to day (default), provider, account or service. Account and service category retain provider detail as in dbt. |
| `/api/providers` | Provider totals in descending order of billed cost |
| `/api/unit-economics` | Billed cost divided separately by active_users, api_calls and transactions |

Each route accepts inclusive `start` and `end` dates (YYYY-MM-DD), exact `provider` and a single `currency` (default USD). Dates use ChargePeriodStart. No currency conversion is applied.
Invalid ranges or counts return 422, no matching rows return 404, and unavailable billing data returns 503.

SQL sums skip missing prices. The Oracle Others category has no list cost and returns null for that field.

This example uses hypothetical counts for September AWS charges.

```text
/api/unit-economics?provider=AWS&start=2024-09-01&end=2024-09-30&active_users=100&api_calls=5000&transactions=200
```

Use counts from the same period and provider scope. Omitted or zero counts return null for the corresponding KPI. The bundled logs cover January–February 2024 and cannot establish September usage. The preview uses the same API and leaves counts blank initially.

### Week 4 – Integration and Finalization
- Integrate anomaly detection results.
- Connect backend APIs with the dashboard.
- Perform end-to-end testing.
- Fix errors and improve data consistency.
- Complete technical documentation.

## Proposed Backend Structure

```text
backend/
├── ingestion/
├── normalization/
├── database/
├── api/
│   ├── routes/
│   └── services/
└── tests/

analytics/
├── unit_economics/
├── cost_analysis/
└── anomaly_detection/

dbt/
data/
├── raw/
│   ├── aws/
│   └── azure/
└── processed/

dashboard/
docs/
```

## Expected Deliverables

- Python-based cloud billing data ingestion.
- FOCUS 1.0 standardized billing data.
- Data validation and processing pipeline.
- Parquet-based processed data storage.
- DuckDB integration.
- FastAPI backend services.
- Integration with unit economics and anomaly detection.
- Backend and dashboard integration.
- Technical documentation and testing.

## Project Objective

My objective is to build a reliable backend and data processing pipeline that converts raw cloud billing information into standardized, queryable, and meaningful financial data.

Through this project, I aim to strengthen my practical experience in Python backend development, data engineering, cloud cost analysis, API development, and collaborative software development.

**Project Status:** 

### Week 1: Project Understanding & Data Preparation
**Phase 1 | December 5 – December 11, 2026**

- Studied the project requirements and objectives of FinOpsFlow: Cloud Cost Intelligence & Unit Economics Engine.
- Analyzed the project workflow and identified the required data processing and analytics components.
- Explored and selected the available cloud cost dataset in FOCUS format.
- Downloaded and prepared a dataset containing approximately 10,000 records.
- Examined the dataset structure, columns, data types, and available cost-related attributes.
- Identified important fields such as `BilledCost`, `EffectiveCost`, `ListCost`, `ProviderName`, `ServiceName`, `RegionName`, and billing period details.
- Established the initial GitHub repository and project directory structure.
- Organized the raw datasets for further processing and analysis.

**Technologies Used:** Python, CSV, FOCUS Dataset, Git, GitHub, VS Code.

### Week 2: Data Processing, Normalization & Analytics Setup
**Phase 2 | December 12 – December 18, 2026**

- Converted the prepared 10,000-row CSV dataset into Apache Parquet format for efficient storage and analytical processing.
- Installed and configured DuckDB for querying structured cloud cost data.
- Executed SQL queries using DuckDB to test data accessibility and query performance.
- Performed data normalization to organize the cloud cost information into a structured format.
- Implemented the normalized data processing workflow while maintaining the original cost values.
- Initialized the dbt analytics project structure for future data transformation and modeling.
- Performed source-to-normalized dataset validation.

**Validation Results:**
- Original dataset records: 10,000.
- Normalized dataset records: 10,000.
- Verified that the original and normalized row counts match.
- Validated preservation of `BilledCost`, `EffectiveCost`, and `ListCost` values.
- Compared original and normalized cost totals to ensure financial data integrity.
- Tested DuckDB query execution and observed improved query execution time in repeated testing.

**Technologies Used:** Python, Pandas, Apache Parquet, DuckDB, SQL, dbt, Git, GitHub.


### Week 2: Verified completion of the available-data pipeline (December 31, 2026)

- Implemented reusable FOCUS-style normalization and validation in `src/normalization/focus_normalizer.py`. The existing normalized Parquet matched the regenerated output and was left unchanged.
- Loaded `focusdata_normalized` into the existing local DuckDB using `scripts/load_normalized.py` without dropping the other source tables.
- Created the dbt staging view and three aggregate tables: `daily_cost`, `account_cost`, and `service_category_cost`.
- Verified source CSV, normalized Parquet, DuckDB and dbt outputs preserve 10,000 records and the original cost totals. All 20 selected dbt build operations passed (4 models, 16 tests; 0 warnings, 0 errors).
- Documented the field mapping and source-data limitations in [data dictionary](docs/data_dictionary.md) and [data quality report](docs/data_quality_report.md).

| Model | Output rows | Records represented |
|---|---:|---:|
| daily_cost | 30 | 10,000 |
| account_cost | 3 | 10,000 |
| service_category_cost | 29 | 10,000 |

Total BilledCost: 151.43009124 USD; EffectiveCost: 101.36188971 USD; ListCost: 158.70702831 USD. The original missing ServiceCategory is preserved in the source and shown under an explicit unclassified reporting category only. Separate raw AWS CUR/Azure billing files and a 10-million-row benchmark are not available; this does not claim certified FOCUS 1.0 compliance or benchmark completion.

Run from the project root: `python src/normalization/focus_normalizer.py` and `python scripts/load_normalized.py`. In `finopsflow_dbt`, create a local profile from `profiles.example.yml` as `local_profile/profiles.yml`, then run `dbt build --profiles-dir local_profile --select path:models/finopsflow week2_cost_reconciliation`.
