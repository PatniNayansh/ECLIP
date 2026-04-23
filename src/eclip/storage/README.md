# src/eclip/storage/ — Phase 2: Storage Layer

This package persists ingested and processed lidar data as CF-compliant NetCDF files
locally, then syncs them nightly to AWS S3 as the primary long-term store.

It is the persistence backbone of ECLIP. Every other module reads and writes data
through the storage layer — nothing bypasses it.

See CLAUDE.md §11 Phase 2 for the full deliverable list.
See `docs/data-schema.md` for the NetCDF schema (written in Phase 2).
See `docs/decisions/ADR-0004-storage-s3-vs-local.md` for the storage strategy decision.

---

## Planned contents (Phase 2)

| Module | Purpose |
|---|---|
| `schema.py` | NetCDF schema constants: dimension names, variable names, units, CF attributes |
| `writer.py` | Typed Python objects → daily NetCDF files (one per site per scan mode) |
| `reader.py` | NetCDF → typed Python objects for downstream processing |
| `s3_sync.py` | Idempotent nightly upload to S3 with checksum verification and retry |
| `paths.py` | Local staging directory layout and S3 key naming convention |

## Open questions that block Phase 2

- **Q9** — AWS S3 account, bucket name, region, and budget ceiling unknown. `s3_sync.py`
  cannot be written until confirmed (ADR-0004).
- **Q2** — Site IDs needed for directory paths and NetCDF global attributes.

## Interface with adjacent modules

- **Upstream:** consumes typed objects from `src/eclip/ingestion/` and
  `src/eclip/processing/`.
- **Downstream:** supplies NetCDF readers to `src/eclip/processing/`,
  `src/eclip/products/`, `src/eclip/validation/`, and `src/eclip/visualization/`.
- **External:** writes to local filesystem; syncs to AWS S3.
