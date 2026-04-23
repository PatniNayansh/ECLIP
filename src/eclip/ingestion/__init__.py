"""
ECLIP ingestion layer — Phase 1. Not yet implemented.

Responsibility: reliably read raw Halo Doppler lidar data from both measurement sites
into well-typed Python objects, covering VAD, Stare, and Wind Profile inputs.

This module wraps the upstream `doppy.raw` parsers (HaloHpl, HaloBg, HaloSysParams)
with ECLIP-specific concerns:
- Site-aware tagging: every parsed record is labelled with its site ID.
- File-watcher service: detects new .hpl / Background_*.txt files and triggers ingestion.
- Scan-mode routing: routes VAD, Stare, and background files to the correct parser.
- Error handling: QC-flags bad files rather than crashing the pipeline.

See docs/api-doppy.md for the doppy raw API this module calls.
See CLAUDE.md §11 Phase 1 for the full deliverable list.
See docs/decisions/ADR-0006-streamline-variant.md (placeholder) — StreamLine variant
for System 289 must be confirmed before Phase 3 calibration (open question Q5).
"""
