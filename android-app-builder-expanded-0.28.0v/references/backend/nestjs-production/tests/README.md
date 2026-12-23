# PostgreSQL fixture execution boundary

These tests target a **fresh, dedicated disposable integration database**, never a production, staging, developer-shared, or customer database. The shell runner refuses to proceed unless `ALLOW_DISPOSABLE_DB_TESTS=YES`, the current database name ends in `_test`, all role URLs select the same database, and expected roles are provided. It does not create/drop/reset a database or apply migrations. The fixture login has seed privileges; the test database should be recreated by its operator before every run because the producer test commits deterministic fixture IDs.

Prerequisites: PostgreSQL client tools (`psql`, `pg_dump`, `pg_restore`, `createdb`, `dropdb` as applicable); role provisioning documented in the parent README; Flyway (or approved migration runner) already applied to the disposable database; fixture admin can seed synthetic rows; app/outbox/job runtime URLs connect as their respective non-owner roles. Do not place passwords in shell history or package files; prefer `.pgpass`, `PGSERVICE`, or a secret manager. The script checks the database name and role separation but cannot prove the server is not a production endpoint—operator must provision a truly isolated disposable server.

Example after provisioning/migration, with credentials supplied outside shell history:

```bash
ALLOW_DISPOSABLE_DB_TESTS=YES \
TEST_ADMIN_URL='postgresql://fixture_admin@localhost/saas_it_test' \
TEST_APP_URL='postgresql://saas_app@localhost/saas_it_test' \
TEST_OUTBOX_URL='postgresql://saas_outbox_worker@localhost/saas_it_test' \
TEST_JOB_URL='postgresql://saas_job_worker@localhost/saas_it_test' \
bash references/backend/nestjs-production/scripts/run_pg_integration.sh
```

The scripts are integration scaffolds, not proof that the absent Nest repository adapters already execute these transactions. The fixtures contain only synthetic identifiers/values. Tests do not execute concurrent sessions to establish a throughput/locking SLA, and a clean run is not a penetration test.

The restore smoke test additionally requires a separate admin URL with permission to create/drop a brand-new database, an explicit disposable restore name, and `ALLOW_RESTORE_DB_CREATE_DROP=YES`. It dumps only the named `_test` source database and creates a new randomly named target under `saas_restore_test_`; it refuses an existing target and drops only the database it itself created. It does not configure WAL/PITR or prove production RTO/RPO.
