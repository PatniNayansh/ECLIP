# ADR-0006: Halo Photonics StreamLine Variant for System 289
Date: 2026-04-26
Status: Proposed (placeholder — open question Q5; must be resolved before Phase 3)

## Context

ECLIP's core SNR correction algorithm is drawn from Vakkari et al. (2019,
*Atmospheric Measurement Techniques*, DOI: 10.5194/amt-12-839-2019). That paper
characterizes the noise floor behavior separately for three Halo Photonics StreamLine
variants: **StreamLine**, **StreamLine Pro**, and **StreamLine XR**. The amplifier
correction coefficients and background-check calibration procedure differ across variants.

ECLIP's instrument is identified as:

- **System ID:** 289
- **Vendor:** Lumibird (Halo Photonics)
- **Branded model:** StreamLine-CR

The "StreamLine-CR" branding was introduced by Lumibird after their acquisition of Halo
Photonics. The mapping from "StreamLine-CR" to the Vakkari et al. variant classification
(StreamLine / Pro / XR) is **not documented in public literature** and must be confirmed
with Lumibird or from the instrument's internal configuration files.

This ADR must be resolved and its status changed to "Accepted" **before Phase 3
(SNR Post-Processing) begins.** Using the wrong variant coefficients would silently
corrupt every SNR correction output.

Open questions:

- **Q5**: Which Vakkari et al. variant does System 289 correspond to?
- Is there a hardware serial-number or firmware version that unambiguously identifies
  the variant?
- Does the `doppy` upstream library already encode variant detection logic that can be
  reused (check `src/doppy/` for any variant-selection code)?
- If the instrument is a "Pro" variant, are the Appendix A coefficients from Vakkari et al.
  directly applicable, or does Lumibird's rebranding introduce hardware changes?

## Decision

**TBD.** To be confirmed by one of the following methods (in order of preference):

1. Inspect the instrument's internal `.ini` or system-info file for a model or variant
   string (request from the lab).
2. Contact Lumibird support with System ID 289 and ask for the Vakkari variant mapping.
3. Empirically determine the variant from background-check noise statistics on a known
   dataset (use as a cross-check only — not as the primary identification method).

Record the confirmed variant and the evidence here when resolved.

## Alternatives considered

Not applicable — this is a factual question about hardware, not a design choice.
The three possible outcomes are:

| Variant | Vakkari §ref | Notes |
|---|---|---|
| StreamLine | §3.1 | Older model; lower pulse energy |
| StreamLine Pro | §3.2 | Higher sensitivity; different amplifier |
| StreamLine XR | §3.3 | Extended-range variant |

## Consequences

**Before resolution:**
- Phase 3 implementation must not hard-code any variant-specific coefficients.
- Any prototype processing code must be clearly marked as using placeholder coefficients.

**After resolution:**
- Phase 3 implementation uses the confirmed coefficients from the correct Vakkari et al.
  section.
- A regression test pins the corrected SNR output on a known input day so that any future
  code change that accidentally shifts the coefficients is immediately detected.
- This ADR is updated to "Accepted" with the confirmed variant and evidence.
