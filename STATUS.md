<!-- SPDX-License-Identifier: CC0-1.0 -->

# Status and assurance boundary

## Current status

The paper is an **unrefereed candidate manuscript**, version 0.1.1. Its
mathematical claim text remains that of the 27 July 2026 manuscript; version
0.1.1 is a citation-robustness release dated 28 July 2026. It should be cited
with the candidate status preserved.

## What has been checked for this release

- The LaTeX source compiles without unresolved references or LaTeX layout
  warnings in the recorded environment.
- All PDF fonts are embedded, text extraction succeeds, and every page was
  rendered and inspected for clipping or broken glyphs.
- The deterministic verifier runs to completion in about 11–14 seconds in
  the recorded environments.
- The verifier reproduces the transverse cocycle, the generic witness, the
  complete finite-field census for `q=2,3,5,7`, the `F_11` witness, the
  characteristic-3 identities, and the simple-root statistics.
- Regenerated CSVs match the checked-in tables byte-for-byte; optimized mode
  fails closed; known resultant fixtures pass; and a deliberately ablated
  point-count formula is rejected.
- The authoritative 41-reply WordPress API snapshot is hash-bound; the three
  load-bearing comment identities, timestamps, permalinks and attribution
  phrases pass the offline gate. At release time, each also passed three API
  and two rendered routes.
- Every byte of `paper.tex` before the bibliography matches the original
  `v0.1-candidate` manuscript, so no claim text changed in version 0.1.1.
- A separate Anthropic-model audit is repository-reported, but its underlying
  artefact is not included and it is not treated as independent external
  reproduction.

## What has not been established

- Independent external reproduction of the complete result.
- Peer review or independent expert human verification.
- Formal proof assistant verification.
- A complete search of all mathematical literature or a definitive priority
  claim.
- A proof of the proposed `(3,4)` or general `(m,m+1)` extension.
- Bit-for-bit PDF reproducibility across different TeX distributions.

## Epistemic role of the code

The code is an audit layer. The exotic-sphere conclusion depends on the
published Dubouloz–Finston criterion. The universal quadratic–cubic theorem
depends on the class stratification and Hodge–Deligne proof in the paper.
Finite-field agreement makes transcription or sign errors less likely; it
does not replace those arguments.
