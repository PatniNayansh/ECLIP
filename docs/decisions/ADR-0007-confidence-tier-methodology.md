# ADR-0007: Confidence-Tier Methodology for Candidate Pollution Sources
Date: 2026-04-26
Status: Proposed (placeholder — methodology to be designed in Phase 4.5 / Phase 5)

## Context

ECLIP's logic model lists **"candidate source lists with confidence tiers (high / medium /
low)"** as a first-class deliverable (CLAUDE.md §2.3). Each detected pollution hotspot must
carry a documented confidence score that is transparent enough for:

- **Partner organizations and NYCDOH** to distinguish actionable detections from uncertain
  ones when preparing policy memos or community briefs.
- **Researchers** to reproduce the tier assignment from published code and data.
- **Students** to understand and critique the methodology as part of SDEVU4650.

The confidence tier is not just a data-quality flag — it is a policy-relevant judgment
that must be defensible in public.

Inputs that will inform tier assignment (to be designed in Phase 4.5):

- **SNR-corrected backscatter** (β) magnitude and spatial coherence.
- **Agreement with external references**: NYCCAS, community sensor networks (Phase 4.5
  Cross-Source Validation module). High agreement with a co-located reference sensor
  increases confidence; disagreement or absence of reference data reduces it.
- **Meteorological context**: wind direction/speed from VAD; boundary-layer height from σ²_w.
  Detections consistent with transport from a known source class score higher.
- **Persistence and repeatability**: a hotspot seen on multiple independent days scores
  higher than a one-time detection.
- **Detection geometry**: near-range returns (higher SNR) score higher than far-range.
- **Potential confounders**: cloud contamination, precipitation, sea-salt aerosol — known
  false-positive sources reduce confidence.

Open questions:

- **What scoring function maps these inputs to a tier?** Options include: hand-crafted
  thresholds, a weighted linear score, a decision tree, or a Bayesian model. The choice
  affects interpretability and auditability — important for policy use.
- **Who signs off on the tier boundaries?** The PI, NYCDOH, and partner orgs should review
  the methodology before any source list is published.
- **How are the tiers documented in the output data?** Each detection record must carry
  the tier label, the underlying score, and the input values that drove it — not just
  "High/Medium/Low" with no provenance.
- **How does the methodology handle sites with no co-located reference sensor?** A detection
  at a site with no NYCCAS or community sensor nearby cannot benefit from cross-source
  corroboration. Tier capping? Separate reporting?

## Decision

**TBD.** To be designed collaboratively with the PI, NYCDOH, and SBU during Phase 4.5.
The methodology must be reviewed and approved before Phase 5 (Visualization & Reports)
produces any partner-facing source lists.

## Alternatives considered

### Simple threshold on β magnitude
Fast and transparent. But ignores corroborating evidence — a strong β spike with no
reference agreement is a speculative detection.

### Cross-source agreement required for "High" tier
Defensible for policy, but delays any "High" detections until reference data is available.
May be appropriate given the equity stakes.

### Machine-learning classifier
Powerful but opaque. Hard to audit, explain to non-technical partners, or defend in a
public meeting. Not recommended for the primary tier-assignment methodology; could be used
as a supplementary signal if validated.

## Consequences

**Until resolved:**
- Phase 5 output code must not hard-code tier thresholds.
- Any prototype visualization that shows confidence tiers must display a prominent
  "methodology TBD — not for policy use" disclaimer.

**After resolved:**
- Tier assignment is implemented in `src/eclip/products/` (or `validation/`) as a
  documented, tested module with named constants for all thresholds.
- The methodology is summarized in plain language in every partner brief that includes a
  source list.
- A parity table shows tier assignment outcomes against the reference datasets so partners
  can evaluate the methodology empirically.
