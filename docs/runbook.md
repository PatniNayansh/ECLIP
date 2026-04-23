# ECLIP Operational Runbook

On-call guide for diagnosing and recovering from pipeline failures across both ECLIP
measurement sites.

**Status:** TODO — to be written in Phase 6 (Operationalization).

---

## Scope

This runbook covers:
1. How to check system health (ops-health pings, uptime dashboards)
2. Common failure modes and their remediation steps
3. Site-specific procedures (site A and site B — locations TBD, see Q2)
4. S3 sync failures and recovery
5. QC alert interpretation and escalation
6. How to trigger a manual re-processing run
7. How to reach instrument operators at each site
8. Escalation contacts (PI, co-Is, site facilities)

---

## Health indicators

TODO — Phase 6 deliverable. The `src/eclip/ops/` module will emit:
- Heartbeat pings (last-file-received timestamp per site)
- Disk-free warnings per site
- S3 sync status (last successful offload timestamp)
- QC pass rate (daily %)

---

## Common failure scenarios

TODO — to be filled in as the pipeline is deployed and incidents are observed.

Scenarios to document:
- Instrument offline (no new `.hpl` files for > N hours)
- Background check file missing (processing halted)
- S3 sync stalled (network / credential issue)
- QC pass rate drops below threshold
- Pipeline crash (exception in ingestion / processing / storage)

---

## Open questions affecting this document

- Q2 — site addresses and facilities contacts unknown
- Q9 — S3 credentials and recovery procedures unknown
