"""
ECLIP visualization layer — Phase 5. Not yet implemented.

Responsibility: turn processed lidar data and validation results into research
deliverables — static publication figures, an interactive dashboard, a parity
dashboard, reproducible notebooks, and non-technical partner briefs.

This module owns:
- Time-height curtain plots of aerosol backscatter (β) and vertical velocity
  variance (σ²_w) — matplotlib for publication, Plotly for interactive use.
- Interactive dashboard showing hotspot detections with per-detection confidence
  tiers over the NYC map. Dashboard framework TBD (Dash / Streamlit / Panel).
- Parity dashboard: side-by-side ECLIP vs. NYCCAS vs. community-sensor comparison.
- Candidate source list: tabular and map view with high / medium / low confidence
  tiers per hotspot. Tier methodology in docs/decisions/ADR-0007 (placeholder).
- Reproducible notebook + cleaned dataset: primary research artifact, runnable
  end-to-end by an outside researcher. Lives in notebooks/research/.
- Export utilities: static figures suitable for publication (300 dpi, correct fonts).
- Partner briefs: concise non-technical summaries. Lives in reports/partner-briefs/.
  Cadence and format depend on open question Q12.

Dashboard and visualization design must be accessible to non-scientist stakeholders
and to SDEVU4650 students (CLAUDE.md §8 and §9).

See CLAUDE.md §11 Phase 5 for the full deliverable list.
"""
