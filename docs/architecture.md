# ECLIP Architecture

This document describes the ECLIP system design: how data flows from raw lidar files to
research deliverables, where each module lives, and how the ECLIP pipeline relates to the
upstream `doppy` engine.

**Status:** TODO — to be written during Phase 1 as the first modules are implemented.
The section headings below define the expected structure.

---

## Pipeline overview

TODO — one-paragraph narrative of the end-to-end flow:
raw `.hpl` files → ingestion → local NetCDF → S3 → SNR processing → derived products →
validation → visualization → partner briefs / dashboard.

---

## Dataflow diagram

TODO — ASCII or Mermaid diagram showing the data transformation steps, the modules
responsible for each, and the storage layers (local NetCDF staging, S3 primary store).

---

## Module boundaries

TODO — one paragraph per module describing:
- What it owns (inputs it consumes, outputs it produces)
- What it does NOT own (what it delegates to doppy or another module)
- Its phase of the build plan

Modules to document:
- `src/eclip/ingestion/` — Phase 1
- `src/eclip/storage/` — Phase 2
- `src/eclip/processing/` — Phase 3
- `src/eclip/products/` — Phase 4
- `src/eclip/validation/` — Phase 4.5
- `src/eclip/visualization/` — Phase 5
- `src/eclip/ops/` — Phase 6
- `src/doppy/` — upstream engine (read-only)

---

## Data schema summary

TODO — high-level summary of the NetCDF schema (dimensions, key variables, units).
Full schema is in `docs/data-schema.md` (Phase 2).

---

## Key design decisions

All design decisions are recorded as ADRs in `docs/decisions/`. Open questions that will
inform future architecture decisions are logged as Q1–Q12 in `docs/decisions/README.md`.
