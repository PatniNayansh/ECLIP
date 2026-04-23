# src/eclip/visualization/ — Phase 5: Visualization and Reports

This package turns processed lidar data and validation results into research
deliverables: static publication figures, an interactive hotspot dashboard, a parity
dashboard comparing ECLIP to reference sensors, and non-technical partner briefs.

Outputs must be accessible to non-scientist stakeholders and SDEVU4650 students, not
only to atmospheric scientists (CLAUDE.md §8 and §9).

See CLAUDE.md §11 Phase 5 for the full deliverable list.

---

## Planned contents (Phase 5)

| Module | Purpose |
|---|---|
| `curtain.py` | Time-height curtain plots of β and σ²_w (matplotlib for publication, Plotly for interactive) |
| `dashboard.py` | Interactive hotspot map and time series (framework TBD: Dash / Streamlit / Panel) |
| `parity.py` | Parity dashboard: ECLIP vs. NYCCAS vs. community sensors side-by-side |
| `source_list.py` | Candidate source list with high/medium/low confidence tiers, tabular and map view |
| `export.py` | Static figure export utilities (300 dpi, publication-ready fonts and axes) |
| `briefs.py` | Partner brief generation helpers; output goes to `reports/partner-briefs/` |

## Open questions affecting Phase 5

- **Q10** — Neighbourhood granularity for hotspot reporting (block / census tract /
  community district) affects the map layer design.
- **Q12** — Partner brief cadence and format (one-pager vs. slide deck) affects `briefs.py`.
- Dashboard framework (Dash / Streamlit / Panel) to be decided via ADR before Phase 5 starts.

## Interface with adjacent modules

- **Upstream:** reads product NetCDF from `src/eclip/storage/`; consumes confidence
  tiers and metrics from `src/eclip/validation/`.
- **Downstream:** writes static figures, HTML dashboards, and brief documents to
  `reports/` and the dashboard hosting environment.
