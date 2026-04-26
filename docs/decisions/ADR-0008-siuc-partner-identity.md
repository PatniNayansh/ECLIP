# ADR-0008: SIUC Partner Identity
Date: 2026-04-26
Status: Proposed (placeholder — open question Q4; clarification needed from the PI)

## Context

CLAUDE.md §7 lists **SIUC** as one of ECLIP's three co-design partners alongside SBU
(Stony Brook University) and NYCDOH. SIUC's role is described generically as a co-design
partner, but the acronym is not expanded and the organization's specific contribution to
ECLIP is not documented.

This matters because:

- Partner briefs and published outputs must correctly attribute all collaborating
  institutions.
- Measurement site locations (open question Q2) may be affiliated with SIUC if it is a
  community organization with a physical presence in the study area.
- Data-sharing agreements, IRB protocols, and site-access permissions may require SIUC's
  formal identity.
- Student materials for SDEVU4650 should accurately describe who ECLIP's partners are.

Candidate expansions identified in CLAUDE.md §7:

1. **Southern Illinois University Carbondale** — a major research university. Would be an
   academic partner; possible role in atmospheric science or urban planning.
2. **A local community-based organization (CBO)** — perhaps a NYC environmental-justice or
   public-health advocacy group. Would be a community co-design partner; likely connected
   to one of the measurement sites and the equity framing.
3. **Another partner institution** — not yet identified.

The community-based organization interpretation is consistent with ECLIP's equity and
community-engagement framing (CLAUDE.md §9), where partner organizations use ECLIP evidence
"in meetings, memos, or pilots." A university partner in Illinois would be an unusual fit
for a NYC neighborhood air-quality study.

Open questions:

- **Q4**: What does SIUC stand for in the ECLIP context? What is their specific role?
- What data or resources does SIUC contribute to ECLIP?
- Is SIUC affiliated with one of the two measurement sites?
- Does SIUC have a formal data-sharing or collaboration agreement with Columbia?

## Decision

**TBD.** To be confirmed by the PI. Once confirmed:

- Update this ADR to "Accepted" with the full organization name and role description.
- Update `CLAUDE.md` §7 with the confirmed expansion.
- Update `docs/glossary.md` to define SIUC.
- Reflect SIUC's role accurately in any partner brief template.

## Alternatives considered

Not applicable — this is a factual question about a named collaborator.

## Consequences

**Until resolved:**
- All partner-facing documents should use "SIUC (identity TBD)" rather than expanding
  the acronym incorrectly.
- Do not create any data-sharing or site-access scaffolding that assumes a specific SIUC
  identity.

**After resolved:**
- Any Phase 4.5 ingestion adapters that depend on SIUC-provided data (sensor networks,
  measurement site files) can be implemented with the correct organization context.
- Partner brief templates are updated to include SIUC's confirmed role description.
