# src/eclip/ingestion/ — Phase 1: Data Ingestion

This package reliably reads raw Halo Doppler lidar data from both ECLIP measurement
sites into well-typed Python objects, covering VAD, Stare, and background check inputs.

It is the first stage of the ECLIP pipeline. Nothing downstream runs until ingestion
has produced clean, site-tagged, scan-mode-labelled Python objects.

See CLAUDE.md §11 Phase 1 for the full deliverable list and acceptance criteria.

---

## Planned contents (Phase 1)

| Module | Purpose |
|---|---|
| `hpl_parser.py` | Wrap `doppy.raw.HaloHpl.from_srcs()` with site-ID tagging and scan-mode routing |
| `bg_parser.py` | Wrap `doppy.raw.HaloBg.from_srcs()` with site-ID tagging and filename-based timestamp extraction |
| `models.py` | Pydantic or dataclass models for `MeasurementProfile`, `BackgroundCheck`, `ScanModeMetadata` |
| `watcher.py` | File-watcher service: detects new `.hpl` / `Background_*.txt` files and triggers ingestion |
| `site.py` | Site configuration (ID, directory paths, instrument serial) — depends on Q2 |

## Open questions that block Phase 1

- **Q2** — Site locations and directory paths unknown. `site.py` cannot be written until confirmed.
- **Q5** — StreamLine variant for System 289 unknown. Variant determines which scan-mode
  header fields to trust. Confirm before Phase 3 calibration (ADR-0006).
- **Q11** — Sample `.hpl` + `Background_*.txt` files needed for unit tests. Request from lab.

## Interface with adjacent modules

- **Upstream:** reads raw files from disk (no upstream module dependency).
- **Downstream:** produces typed objects consumed by `src/eclip/storage/` (Phase 2).
- **doppy dependency:** calls `doppy.raw.HaloHpl`, `doppy.raw.HaloBg`,
  `doppy.raw.HaloSysParams` — see `docs/api-doppy.md`.
