# Implementation sequence
1. Restore RetailSalesDB on SQL Server EC2 and validate counts.
2. Configure DMS source and S3 target; full-load eight tables.
3. Run Glue CSV-to-Parquet transformation with audit metadata.
4. Load Redshift public retail tables and validate counts.
5. Configure Customers CDC and add change sequence; isolate incompatible older files.
6. Transform CDC, load staging and apply stored procedure; verify I/U/D and replay.
7. Configure IAM database identity and grants; orchestrate Glue and Redshift using JSONata and status polling.
8. Configure 15-minute EventBridge schedule; verify execution.
9. Disable schedule, delete DMS task and instance, stop EC2.

This is a historical implementation guide, not a turnkey deployment. Recover original DDL, procedure, endpoint settings and scripts before reproducing.
