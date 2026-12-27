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
