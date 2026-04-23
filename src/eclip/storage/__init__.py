"""
ECLIP storage layer — Phase 2. Not yet implemented.

Responsibility: persist ingested and processed data as CF-compliant NetCDF files
locally, then sync nightly to AWS S3 as the primary long-term store.

This module owns:
- NetCDF schema definition (dimensions, variables, units, CF attributes, site ID).
- Writer: typed Python objects → daily NetCDF files, one per site per scan mode.
- Reader: NetCDF → typed Python objects for downstream processing and validation.
- S3 sync: idempotent nightly upload from each site's staging directory to S3,
  with checksum verification and retry logic.

Storage strategy recorded in docs/decisions/ADR-0004-storage-s3-vs-local.md.
Full schema documented in docs/data-schema.md (Phase 2 deliverable).
S3 configuration (bucket, region, credentials) depends on open question Q9.

See CLAUDE.md §11 Phase 2 for the full deliverable list.
"""
