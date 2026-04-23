"""
ECLIP operational health layer — Phase 6. Not yet implemented.

Responsibility: keep ECLIP running reliably across both sites without manual
babysitting — health pings, automated QC summaries, scheduling, and alerting.

This module owns:
- Operational health pings: per-site heartbeat (last-file-received timestamp,
  disk-free, S3 sync status). Emitted on a configurable interval from day one.
- QC summaries: daily and weekly automated reports on pass rates, uptime, and
  data-quality flags.
- Scheduler integration: triggers nightly S3 sync, weekly roll-ups, and
  mid-term / end-of-semester syntheses. Scheduler TBD (cron / Prefect / Airflow).
- Alerting: notifies the PI when the pipeline fails, disk space is low, or
  QC pass rates drop below threshold.
- Event log: operational record-keeping (scan counts, incidents, maintenance).
- Runbook support: see docs/runbook.md for the on-call guide (Phase 6 deliverable).

Health pings are a day-one deliverable per CLAUDE.md §5 — they should be among
the first things wired in Phase 6, not left to the end.

See CLAUDE.md §11 Phase 6 for the full deliverable list.
"""
