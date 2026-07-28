<!-- SPDX-License-Identifier: CC0-1.0 -->

# Assurance record

This document separates archive integrity, executable replay, the semantic
bridge to the mathematics, and external validation.

## Supplied archive

- **Input:** `exotic_affine_spheres_quadratic_cubic_candidate_bundle.zip`
- **Input SHA-256:**
  `eb519d08747e8354862f14eb62da4133e2863198fee8e3f0a9ed3eec49d1e6ea`
- **Archive result:** CRC check passed; 20 ordinary entries; no symlinks or
  unsafe paths.
- **Supplied manifest:** every listed file matched.
- **Supplied PDF:** 13 A4 pages; `qpdf --check` reported no structural
  errors; all fonts were embedded.

These checks establish the integrity of the received bundle, not the truth
of its claims.

## Candidate-release replay

The verifier was replayed in an isolated Python 3.13.5 environment with
SymPy 1.14.0, NumPy 2.3.5, and mpmath 1.3.0. The normal transcript and all
three generated CSVs matched the checked-in evidence byte-for-byte.

The release controls also establish that:

- `python -O` refuses to run the verifier, preventing silent removal of its
  assertions;
- known coprime and common-factor resultant fixtures have the expected
  outcomes;
- omitting the `-q^3` term from the point-count formula creates mismatches
  for all 63 projective functionals over `F_2`; and
- the release manifest validates.

As additional publisher-side spot checks, a separately written
polynomial-gcd-plus-infinity test agreed with the Sylvester zero/nonzero
classification for every projective pair over `F_2`, `F_3`, and `F_5`, and
direct pair enumeration agreed with the grouped NumPy census for every
functional over `F_2` and `F_3`. These auxiliary checks are not included as
release code and are not external reproduction.

## Citation and provenance gate

`thread_snapshot_2026-07-28.json` fixes the 41-reply public-API state used for
the release. `verify_citation_snapshot.py` deterministically checks its hash,
inventory, required authors, timestamps, permalinks and attribution phrases.
For this repository it also checks every requested ecosystem link and
requires the SHA-256 of all manuscript bytes before the bibliography to match
`v0.1-candidate`.

The release-time live gate checked the complete replies API, individual v1.1
and v2 comment APIs, the rendered page and each `replytocom` route. It also
fetched the requested ecosystem sources through their primary routes. A
single not-found/cache-hidden route is escalated to the other routes; a
content conflict is a hard failure. These checks establish citation
robustness and attribution, not the truth of the mathematical claims.

## Manuscript audit

Before release, the gcd-one parametrisation was strengthened with an explicit
regular-inverse argument using the degree-one subresultant and residual
factor bundles. The Grothendieck-class proof was also strengthened by stating
the Zariski-local triviality of the `A^1`- and `A^2`-families whose classes
are used.

The Dubouloz–Finston source was checked directly: its Theorem 2.5 applies to
the nonhomogeneous numerator in this manuscript because its total degree is
strictly below `m+n-2`, while `X(1,1,1)` lies in the maximal-degree class.

## Assurance layers

| Layer | Current evidence | Not established |
|---|---|---|
| File integrity | SHA-256 manifest and release hashes | Mathematical correctness |
| Source/build | TeX compiles; PDF structurally checks and renders | Bit-reproducible PDF across TeX systems |
| Formula execution | Exact replay, regenerated-table comparison, fixtures, ablation | Coverage of the general geometric proofs |
| Semantic bridge | Claim map, manuscript explanations, proof-strengthening edits | Formal proof that code encodes every intended object |
| Provenance | Hash-bound thread snapshot, multi-route citation receipt, public-source comparison, and repository-reported roles | Externally audited authorship, independence, or priority |
| External validation | Public issue and prerelease surfaces for scrutiny | Independent external reproduction, peer review, or formalisation |

See `verification_receipt.json` for machine-readable commands and hashes and
`AI_INDEX.md` for claim-level coverage.
