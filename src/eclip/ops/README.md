# src/eclip/ops/ — Phase 6: Operationalization

This package keeps ECLIP running reliably across both measurement sites without manual
intervention — health pings, automated QC summaries, scheduler integration, and alerting.

Operational health pings are a **day-one Phase 6 deliverable**, not polish (CLAUDE.md §5).
They should be among the first things implemented in Phase 6.

See CLAUDE.md §11 Phase 6 for the full deliverable list.
See `docs/runbook.md` for the on-call guide (written alongside this phase).

---

## Planned contents (Phase 6)

| Module | Purpose |
|---|---|
| `heartbeat.py` | Per-site health pings: last-file-received, disk-free, S3 sync status |
| `qc_report.py` | Daily and weekly automated QC summaries: pass rates, uptime, data-quality flags |
| `scheduler.py` | Trigger nightly S3 sync, weekly roll-ups, syntheses (cron / Prefect / Airflow TBD) |
| `alerts.py` | Notify PI on pipeline failure, low disk, or QC pass rate below threshold |
| `event_log.py` | Operational record-keeping: scan counts, incidents, maintenance log |

## Open questions affecting Phase 6

- Scheduler framework (cron / Prefect / Airflow) to be decided via ADR before Phase 6.
- Alerting channel (email / Slack / PagerDuty) to be confirmed with PI.
- **Q2** — Site-specific paths and infrastructure details needed for `heartbeat.py`.
- **Q9** — S3 credentials needed for `heartbeat.py` S3 sync status check.

## Interface with adjacent modules

- **Upstream:** monitors all pipeline stages (ingestion, storage, processing, products,
  validation, visualization).
- **Downstream:** emits health pings and alerts to external channels; writes event log
  to `src/eclip/storage/`.
