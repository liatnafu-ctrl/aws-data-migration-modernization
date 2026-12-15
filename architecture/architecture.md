# Architecture
```mermaid
flowchart LR
 A[SQL Server on EC2] --> B[AWS DMS]
 B --> C[S3 CSV full load and CDC]
 C --> D[Glue PySpark]
 D --> E[S3 Parquet]
 E --> F[Redshift Serverless]
 F --> G[CDC staging]
 G --> H[CDC procedure]
 H --> I[Customers target]
 H --> J[Control tables]
 K[EventBridge Scheduler] --> L[Step Functions]
 L --> D
 L --> M[Redshift Data API]
 M --> F
```
Full-load covers eight tables; automated CDC covers Customers only. Scheduler is disabled after demonstration.
