# Troubleshooting
- Mixed CDC schemas: isolate old files without change sequence.
- Event ordering: use DMS change sequence rather than file timestamp alone.
- Redshift federated permissions: initialize role database identity, grant required objects; avoid admin password reset.
- SQL quoting: use JSONata expressions for execution-name batch identifier.
- Data API asynchronous execution: poll until FINISHED, FAILED or ABORTED.
- Future hardening: prevent overlapping runs, add retry/backoff and alerting, validate late events and recovery.
