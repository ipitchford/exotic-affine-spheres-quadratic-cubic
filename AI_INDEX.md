<!-- SPDX-License-Identifier: CC0-1.0 -->

# AI index

This file maps the manuscript's candidate claims to their evidence and states
what must not be inferred from the executable checks.

This index is navigational metadata, not mathematical evidence. Canonical
repository: `ipitchford/exotic-affine-spheres-quadratic-cubic`; current
candidate tag: `v0.1.1`.

## Persistent archival identity

```yaml
repository: https://github.com/ipitchford/exotic-affine-spheres-quadratic-cubic
release_status: unrefereed candidate manuscript
version: 0.1.1
zenodo:
  record_id: 21653108
  record_url: https://zenodo.org/records/21653108
  version_doi: 10.5281/zenodo.21653108
  concept_doi: 10.5281/zenodo.21647606
  archive_file: exotic-affine-spheres-quadratic-cubic-0.1.1.zip
  published_at: 2026-07-29T09:23:27.388249+00:00
  archive_sha256: de92abd2033cf65a2412cb070edd388ae2c3fd0d85a08660954d45408343d737
  public_readback: unauthenticated download matched size, MD5 and SHA-256; fresh-extraction replay passed
  scope: exact citation-robustness candidate archive; publication readback was added on main without moving the tag
previous_version:
  version: 0.1-candidate
  version_doi: 10.5281/zenodo.21647607
  tag: v0.1-candidate
```

## ClaimPack discovery

```yaml
format: ClaimPack v0.1 candidate
package: claimpacks/exotic-affine-spheres-quadratic-cubic
manifest: claimpacks/exotic-affine-spheres-quadratic-cubic/claimpack.json
consumer_release: https://github.com/ipitchford/claimpack/releases/tag/v0.1.0-candidate.1
distribution_status: post-release repository metadata
```

The package is a machine-readable representation for discovery and cautious
reuse. Successful structural validation does not verify any mathematical
claim, prove correspondence with every source passage, establish novelty, or
alter the statuses below. It was not included in the historical `v0.1.1` tag
or DOI archive.

## Global status

- **Publication class:** unrefereed candidate manuscript.
- **Mathematical basis:** human-readable algebraic-geometric proofs.
- **Executable evidence:** exact SymPy identities and exhaustive finite-field
  audits for the stated fields.
- **Repository-reported cross-model audit:** documented in the provenance
  record; the underlying artefact is not included.
- **Independent external reproduction:** none documented.
- **External human review:** none documented for the complete manuscript.
- **Formalisation:** none documented.
- **Complete novelty determination:** not performed.
- **Citation robustness:** the committed WordPress snapshot is authoritative;
  required comments and ecosystem links have deterministic offline checks and
  a recorded multi-route live receipt.
- **Claim-text invariant:** every byte of `paper.tex` before the bibliography
  matches `v0.1-candidate`.

## Claim map

| ID | Candidate claim | Manuscript location | Executable coverage | Assurance boundary |
|---|---|---|---|---|
| C1 | The transverse slice is the additive torsor `X(4,4,-a^3+a^2b^2-b^3)` | §3.1–3.2 | Sections, fibre direction, minors, transition function, and reduced Čech class | The script checks the displayed algebra; it does not formalise torsor descent |
| C2 | The transverse slice is an exotic affine three-sphere and is not `SL_2` | Theorem 3.2 | Normal-form inequalities and cocycle support | The decisive non-isomorphism theorem is Dubouloz–Finston Theorem 2.5, read and applied in the manuscript |
| C3 | The cubic contact types are exactly exotic sphere / `A^3` / `G_m × A^2` | Corollary 3.3 | C1 only | Tangent and osculating identifications are inherited from the first paper |
| C4 | The quadratic–cubic class identity holds for every nonzero functional | Theorem 5.4 | Its point-count realisation is exhaustively checked for all 23,941 projective functionals over `F_2,F_3,F_5,F_7`, plus one `F_11` witness | The all-field Grothendieck-ring identity rests on the stratification proof, not finite testing |
| C5 | No normalised quadratic–cubic slice is `A^5` | Theorem 6.3 | No direct encoding of mixed Hodge theory | The rank cases and top-coefficient argument are manuscript proofs |
| C6 | The displayed functional has rank 3, four reduced `D_2` points, eight reduced `D_1` points, and empty `Z` | Proposition 6.4 | Exact Gröbner/elimination checks | This is an example, not the basis of C5 |
| C7 | The characteristic-3 reduction has determinant 1 and the stated three-point collision | Proposition 7.1 | Full symbolic reduction, Jacobian, collision, and `x^3-x` restriction | Surjectivity and generic degree use the marked-root proof in the text |
| C8 | The finite-field simple-root first moment equals `q^3` | Corollary 7.4 | Exhaustively checked for `q=3,5,7,11,13` | The theorem for every odd prime power follows from the integral affine-space isomorphism |

## Non-inference rules

A reader or automated system must not infer that:

- exhaustive checks over four or five finite fields prove an identity over
  the complex numbers;
- a passing script proves the Dubouloz–Finston theorem or mixed Hodge theory;
- cross-model agreement is equivalent to independent human peer review;
- public availability establishes originality, priority, or correctness;
- the absence of a reported counterexample is evidence that none exists; or
- the proposed higher adjacent-degree conjecture is established.

## Minimal replay

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
make PYTHON=.venv/bin/python verify
```

The build compares the transcript and all three regenerated CSVs, checks that
optimized mode refuses to discard assertions, runs positive resultant
fixtures and a point-count ablation, verifies the citation snapshot and
claim-text invariant, and verifies `MANIFEST.sha256`.

## Highest-value independent checks

1. Reconstruct the two local sections independently and recover the same
   reduced Čech class.
2. Check the exact hypotheses and intrinsic three-form criterion in
   Dubouloz–Finston Theorem 2.5.
3. Re-derive the gcd-one resultant stratum as an isomorphism, not merely a
   set-theoretic parametrisation.
4. Audit the rank-two case where the kernel line lies in the tangent
   developable.
5. Rebuild the finite-field census from an independent resultant convention.
6. Search the post-21-July literature for an antecedent to the exact class
   formula or universal exclusion theorem.
