# Architecture Decision Records (ADRs)

This directory records every non-trivial design decision made on ECLIP. See `CLAUDE.md` §10.5 for the rationale and full ADR template.

## ADR template

```
# ADR-NNN: [Short title]
Date: YYYY-MM-DD
Status: Proposed | Accepted | Superseded by ADR-XXX

## Context
What problem are we solving? What constraints apply?

## Decision
What did we decide and why?

## Alternatives considered
What else did we think about, and why did we not pick it?

## Consequences
What are the trade-offs? What does this decision make harder or easier later?
```

## ADR index

| ID | Title | Status | Phase |
|---|---|---|---|
| 0001 | Tech stack | Placeholder — to be written in Phase 0 | 0 |
| 0002 | Fork layout (ECLIP alongside upstream doppy) | Placeholder — to be written in Phase 0 | 0 |
| 0003 | Dev tooling (ruff/mypy/pre-commit wiring) | Placeholder — to be written in Phase 0 | 0 |
| 0004 | Storage — S3 primary vs local NetCDF staging | Placeholder — Phase 2 | 2 |
| 0005 | Open-source license choice | Placeholder — before public release | 0–5 |
| 0006 | StreamLine variant confirmation for System 289 | Placeholder — Phase 1 | 1 |
| 0007 | Confidence tier methodology for candidate source list | Placeholder — Phase 5 | 4.5–5 |
| 0008 | SIUC partner identity and scope of collaboration | Placeholder — Phase 0 | 0 |

---

## Open questions log

This is the live log of open questions raised by ECLIP scope updates. Answer each and then promote the answer into the relevant ADR. Do not delete entries — change their status to `Resolved (see ADR-NNNN)`.

| ID | Question | Status | Blocks |
|---|---|---|---|
| **Q1** | What does the acronym **ECLIP** stand for? | Open | CLAUDE.md title, README hero text |
| **Q2** | What are the two measurement site locations? (addresses, neighborhoods, census tracts) | Open | Phase 1 ingestion, Phase 5 mapping |
| **Q3** | Which community sensor network are we validating against — PurpleAir, a bespoke NYCDOH network, or something else? | Open | Phase 4.5 ingestion adapter |
| **Q4** | What does **SIUC** stand for? Southern Illinois University Carbondale, a local community-based organization, or another institution? | Open | ADR-0008, partner comms |
| **Q5** | Which Vakkari-classification variant (StreamLine / StreamLine Pro / StreamLine XR) is System 289 — branded StreamLine-CR by Lumibird? | Open | ADR-0006, Phase 3 calibration |
| **Q6** | How do we access NYCCAS data — public download, API, direct feed from NYCDOH? What fields and cadence? | Open | Phase 4.5 NYCCAS adapter |
| **Q7** | Open-source license for ECLIP: MIT / BSD-3 / Apache-2.0 / other? Does Columbia / EFPL have a policy? | Open | ADR-0005, public release |
| **Q8** | Course SDEVU4650 calendar: start/end dates, student count, assignment deadlines, when do syntheses (mid-term, end-of-semester) fall? | Open | Revised timeline in CLAUDE.md §11 |
| **Q9** | AWS S3: existing account or new? Bucket-naming convention? Region? Budget ceiling from seed funds? | Open | ADR-0004, Phase 2 S3 sync |
| **Q10** | Neighborhood granularity for hotspot reporting — block, census tract, community district, or something else? | Open | Phase 5 map view, equity framing |
| **Q11** | Sample data availability: can the lab provide a small bundle of `.hpl` + `Background_*.txt` covering all three scan modes (VAD, Stare, Wind) for `tests/eclip/fixtures/`? | Open | Phase 1 unit tests |
| **Q12** | Partner brief cadence and format expectations — one pager? Slide deck? Specific sections required by SBU / SIUC / NYCDOH? | Open | Phase 5 partner briefs |

When you resolve a question, update the row (set status `Resolved (see ADR-NNNN or §X.Y of CLAUDE.md)`) and reflect the answer in the appropriate place in `CLAUDE.md` and/or an ADR.
