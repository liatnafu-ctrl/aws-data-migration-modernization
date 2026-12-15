# AWS Data Migration and Modernization

## Enterprise Data Engineering | Automated CDC | Cloud ETL

An end-to-end cloud data engineering project demonstrating the migration and modernization of a SQL Server retail database using AWS-native services, incremental data processing, automated orchestration, and data warehouse integration.

## 1. Project Overview

This project demonstrates how a traditional relational database can be migrated to a modern AWS cloud data platform using full-load migration and Change Data Capture (CDC).

The solution integrates SQL Server, AWS Database Migration Service (DMS), Amazon S3, AWS Glue, Amazon Redshift Serverless, AWS Step Functions, and Amazon EventBridge Scheduler.

### Key Achievements

- Migrated 110,067 records across eight database tables.
- Implemented full-load migration using AWS DMS.
- Developed PySpark ETL transformations using AWS Glue.
- Converted raw CSV data into Apache Parquet.
- Loaded transformed data into Amazon Redshift Serverless.
- Implemented and validated CDC INSERT, UPDATE, and DELETE operations.
- Implemented CDC change sequencing and duplicate-event protection.
- Automated incremental ETL using AWS Step Functions.
- Validated scheduled pipeline execution using EventBridge.
- Implemented AWS resource cleanup and cost optimization.

## 2. Solution Architecture

```mermaid
flowchart TD
    A[SQL Server 2022 on Amazon EC2] --> B[AWS DMS]
    B --> C[Amazon S3 - Raw Data]
    C --> D[AWS Glue - PySpark ETL]
    D --> E[Amazon S3 - Parquet Data]
    E --> F[Amazon Redshift Serverless]
    F --> G[CDC Staging Tables]
    G --> H[CDC Stored Procedure]
    H --> I[Target Tables]
    H --> J[CDC Control Tables]
    K[Amazon EventBridge Scheduler] --> L[AWS Step Functions]
    L --> D
    L --> M[Redshift Data API]
    M --> F
```

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| SQL Server 2022 | Source relational database |
| Amazon EC2 | Source database hosting |
| AWS DMS | Full-load migration and CDC |
| Amazon S3 | Raw and transformed data storage |
| AWS Glue | Serverless ETL processing |
| Python / PySpark | Data transformation |
| Apache Parquet | Columnar storage format |
| Amazon Redshift Serverless | Cloud data warehouse |
| SQL / PL/pgSQL | Data processing and stored procedures |
| AWS Step Functions | Workflow orchestration |
| Amazon EventBridge | Scheduled pipeline execution |
| AWS IAM | Access and permission management |
| Amazon CloudWatch | Monitoring and execution logs |
| Git / GitHub | Version control and documentation |

## 4. Full-Load Migration Results

Source database: RetailSalesDB

| Table | Migrated Records |
|---|---:|
| Customers | 10,010 |
| Orders | 50,010 |
| OrderDetails | 50,011 |
| Inventory | 11 |
| Payments | 10 |
| Products | 10 |
| Stores | 10 |
| Suppliers | 5 |
| **Total** | **110,067** |

All eight tables were migrated and processed through the full-load pipeline.

## 5. Data Lake Architecture

Amazon S3 provides separate storage locations for different stages of the data pipeline.

| Layer | Purpose |
|---|---|
| Raw | Original full-load CSV files |
| CDC | Incremental database changes |
| Transformed | Full-load Parquet files |
| CDC Transformed | Processed incremental Parquet files |

ETL audit metadata includes:

- ETL load timestamp
- Source file name
- CDC operation type
- CDC change sequence

## 6. Change Data Capture

CDC was implemented and validated using the Customers table.

Supported operations:

- INSERT
- UPDATE
- DELETE

The CDC pipeline captures source database changes, stores them in Amazon S3, transforms them using AWS Glue, and applies them to the Redshift target table.

Change sequence metadata preserves the order of captured database events.

### CDC Control Framework

The implementation includes three control tables:

- Batch control
- File control
- Event control

These tables support batch auditing, processing history, and duplicate-event prevention.

## 7. CDC Validation Results

| Test | Result |
|---|---|
| INSERT operation | Passed |
| UPDATE operation | Passed |
| DELETE operation | Passed |
| CDC event sequencing | Passed |
| Duplicate-event replay protection | Passed |
| Final target record count | 10,010 |
| Remaining CDC test records | 0 |

### Batch Processing Results

| Batch | Read | Inserted | Updated | Deleted | Status |
|---|---:|---:|---:|---:|---|
| CDC-V2-001 | 3 | 1 | 1 | 1 | SUCCESS |
| CDC-V2-002 | 0 | 0 | 0 | 0 | SUCCESS |

The second batch demonstrates successful replay protection without applying previously processed events again.

## 8. Automated Pipeline Orchestration

AWS Step Functions coordinates the incremental ETL workflow.

Workflow stages:

1. Execute AWS Glue CDC transformation.
2. Wait for Glue job completion.
3. Clear the Redshift CDC staging table.
4. Load transformed Parquet files.
5. Execute the CDC stored procedure.
6. Poll the Redshift Data API.
7. Evaluate execution status.
8. Return pipeline success or failure.

Amazon EventBridge Scheduler was configured to trigger the workflow every 15 minutes.

### Automation Validation

| Execution | Duration | Status |
|---|---|---|
| Manual execution | 3 minutes 34 seconds | SUCCESS |
| Scheduled execution | 2 minutes 38 seconds | SUCCESS |

## 9. Security and Access Management

- IAM-based authentication.
- Service-specific execution roles.
- S3 access permissions.
- Redshift database object permissions.
- Stored procedure execution permissions.
- Separation of orchestration and data processing responsibilities.
- Exclusion of credentials and sensitive configuration from version control.

## 10. Technical Challenges and Solutions

| Challenge | Implemented Solution |
|---|---|
| SQL Server CDC configuration | Configured required source database capabilities |
| CDC event ordering | Added DMS change sequence metadata |
| Mixed CDC file formats | Corrected incompatible input data |
| Duplicate CDC processing | Implemented event-level replay protection |
| Redshift permission restrictions | Configured IAM database identity and object grants |
| Step Functions SQL escaping | Migrated workflow expressions to JSONata |
| Asynchronous Redshift execution | Implemented status polling |
| AWS resource costs | Disabled scheduling and removed unnecessary active resources |

## 11. Repository Structure

```text
aws-data-migration-modernization/
├── architecture/
├── docs/
├── sql-server/
├── dms/
├── glue/
├── redshift/
├── step-functions/
├── eventbridge/
├── iam/
├── screenshots/
├── .gitignore
├── LICENSE
└── README.md
```

## 12. Cost Optimization

After successful implementation and validation:

- EC2 instances were stopped.
- DMS replication tasks were deleted.
- DMS replication instance was deleted.
- EventBridge scheduling was disabled.
- Reusable configurations and data assets were retained.

Retained storage and associated AWS resources may continue to incur charges.

## 13. Project Scope and Limitations

This project is a hands-on enterprise-style data engineering demonstration.

- Full-load migration covers all eight source tables.
- Automated CDC was implemented and validated for Customers.
- Scheduled workflow execution was successfully demonstrated.
- Continuous CDC is currently inactive following resource cleanup.
- DMS replication resources must be recreated before resuming CDC.
- Production-scale performance and disaster recovery have not been validated.

## 14. Future Enhancements

- Extend automated CDC to all source tables.
- Implement infrastructure as code using Terraform.
- Introduce automated CI/CD deployment.
- Add automated data quality checks.
- Implement schema evolution handling.
- Add centralized monitoring and alerting.
- Implement concurrency controls and failure recovery.
- Develop analytical dashboards.
- Conduct production-scale performance testing.

## 15. Project Status

- Full-load migration: Completed
- ETL transformation: Completed
- Data warehouse integration: Completed
- CDC validation: Completed
- Automated orchestration: Completed
- Scheduled execution: Completed
- Planned resource cleanup: Completed
- Portfolio documentation: In progress

## License

This repository is licensed under the MIT License.

