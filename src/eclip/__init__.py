"""
ECLIP — Doppler-lidar pipeline for NYC urban pollution hotspot mapping.

ECLIP is built at the Environmental Fluid Dynamics and Atmospheric Physics Lab (EFPL),
Columbia University. It wraps the upstream `doppy` algorithm engine (in `src/doppy/`)
with an automated, multi-site, AWS-backed pipeline covering ingestion, storage,
SNR post-processing, derived products, cross-source validation, visualization, and
operational health monitoring.

Read CLAUDE.md at the repo root before modifying this package.

Submodules (one per pipeline phase):
    ingestion    — Phase 1: raw Halo .hpl and background file parsing, site-aware
    storage      — Phase 2: NetCDF writer/reader and nightly S3 sync
    processing   — Phase 3: SNR post-processing via Vakkari et al. (2019)
    products     — Phase 4: derived quantities (β, MLH, σ²_w, Wind Profile)
    validation   — Phase 4.5: cross-source validation against NYCCAS and community sensors
    visualization — Phase 5: plots, interactive dashboard, parity dashboard, partner briefs
    ops          — Phase 6: health pings, QC summaries, scheduler integration
"""

__version__ = "0.1.0.dev0"
