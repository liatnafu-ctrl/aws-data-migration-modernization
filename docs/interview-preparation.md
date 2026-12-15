# Resume and interview preparation
- Built an AWS migration demonstration processing 110,067 SQL Server records across eight tables using DMS, S3, Glue PySpark and Redshift Serverless.
- Validated Customers CDC insert/update/delete and event replay protection using change sequencing and control tables.
- Orchestrated Glue and Redshift Data API with Step Functions JSONata and EventBridge scheduling.

## Interview prompts
**Why Parquet?** Columnar storage supports efficient analytical scans and compression.
**Why sequence metadata?** Multiple changes can share timestamps; ordering by source change sequence avoids ambiguity.
**How did you validate replay?** A second batch reported zero newly applied events.
**Why poll the Data API?** Submission is asynchronous; successful submission is not successful SQL completion.
**What remains for production?** Multi-table CDC, concurrency, late-event handling, recovery, monitoring, IaC and scale tests.
