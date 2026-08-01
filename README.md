<!-- SPDX-License-Identifier: CC0-1.0 -->

# Exotic affine three-spheres and the quadratic–cubic obstruction

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21647606.svg)](https://doi.org/10.5281/zenodo.21647606)

> **Status: unrefereed candidate mathematical manuscript.**
> The paper presents mathematical arguments plus deterministic exact checks
> of selected formulae. No independent external reproduction, external human
> review of the complete manuscript, peer review, end-to-end formalisation,
> or exhaustive novelty determination is documented.

Machine-readable discovery metadata is available through
[`CLAIMPACK.md`](CLAIMPACK.md) and the embedded
[`claimpack.json`](claimpacks/exotic-affine-spheres-quadratic-cubic/claimpack.json).
It is post-release metadata and does not constitute verification.

## Persistent archive

- **Current version:** `0.1.1` (unrefereed candidate)
- **Exact version DOI:** [10.5281/zenodo.21653108](https://doi.org/10.5281/zenodo.21653108)
- **All versions:** [10.5281/zenodo.21647606](https://doi.org/10.5281/zenodo.21647606)
- **Zenodo record:** [21653108](https://zenodo.org/records/21653108)
- **GitHub tag:** [`v0.1.1`](https://github.com/ipitchford/exotic-affine-spheres-quadratic-cubic/releases/tag/v0.1.1)
- **Archive:** `exotic-affine-spheres-quadratic-cubic-0.1.1.zip`
- **Published:** `2026-07-29T09:23:27.388249+00:00`
- **Archive SHA-256:** `de92abd2033cf65a2412cb070edd388ae2c3fd0d85a08660954d45408343d737`

The exact DOI identifies the `v0.1.1` citation-robustness archive. The
publication timestamp and SHA-256 above were recorded on `main` after an
unauthenticated Zenodo download and fresh-extraction replay; they are not
inside the immutable tag archive, avoiding a self-referential archive hash.
The previous exact version remains
[10.5281/zenodo.21647607](https://doi.org/10.5281/zenodo.21647607).

This bundle continues the candidate manuscript
[*The degree-difference principle and affine slices of binary-form
factorisation spaces*](https://github.com/ipitchford/degree-difference-affine-slices)
at public commit
[`38bb6c2054fd1e231233ee9c1bbd8ebf7b666685`](https://github.com/ipitchford/degree-difference-affine-slices/commit/38bb6c2054fd1e231233ee9c1bbd8ebf7b666685).

The sequel presents three principal results:

1. the transverse linear–quadratic slice is the Dubouloz–Finston torsor
   `X(4,4,-a^3+a^2b^2-b^3)`, hence a specific exotic affine three-sphere
   rather than `SL_2`;
2. every normalised quadratic–cubic slice fails to be affine five-space,
   proved by an exact Grothendieck-class formula and a rank-by-rank
   Hodge–Deligne obstruction; and
3. in characteristic 3, the tangent slice remains affine three-space and the
   induced Keller map exhibits an Artin–Schreier `x^3-x` collision.

## Start here

1. [`paper.pdf`](paper.pdf) or [`paper.tex`](paper.tex) — candidate paper.
2. [`AI_INDEX.md`](AI_INDEX.md) — claim-to-evidence map and non-inference
   rules.
3. [`STATUS.md`](STATUS.md) — assurance boundary.
4. [`verify_paper.py`](verify_paper.py) and
   [`verification_output.txt`](verification_output.txt) — deterministic
   symbolic and finite-field checks.
5. [`ASSURANCE.md`](ASSURANCE.md) — separation of integrity, replay,
   semantics, and external validation.
6. [`PROVENANCE.md`](PROVENANCE.md) and [`SOURCES.md`](SOURCES.md) — roles,
   antecedents, and source-specific credit.
7. [`thread_snapshot_2026-07-28.json`](thread_snapshot_2026-07-28.json),
   [`verify_citation_snapshot.py`](verify_citation_snapshot.py), and
   [`citation_verification_receipt.json`](citation_verification_receipt.json)
   — immutable source state and offline/live citation gates.
8. [`REPLAY_RECEIPT.md`](REPLAY_RECEIPT.md) and
   [`MANIFEST.sha256`](MANIFEST.sha256) — environment, commands, and release
   hashes.

## Exact replay

The recorded environment used Python 3.13.5, SymPy 1.14.0, and NumPy 2.3.5.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r requirements.txt
make PYTHON=.venv/bin/python verify
```

Replay writes generated tables into `build/generated/` and compares them
byte-for-byte with the checked-in CSVs. The verifier refuses to run under
`python -O`, so an optimised invocation fails closed rather than silently
skipping assertions. A semantic control also omits the `-q^3` term from the
point-count formula and requires the resulting mismatch. The full census
takes about 11–14 seconds in the recorded environments.

The same target checks the committed 41-reply WordPress snapshot, all required
permalinks and the byte-invariance of every manuscript line before the
bibliography. The optional `make citation-live` release gate checks three API
routes and two rendered routes per load-bearing comment. A single cache-hidden
route escalates to the remaining routes rather than auto-failing.

## PDF rebuild

```sh
make TECTONIC=tectonic pdf-tectonic
# Or, with a complete TeX Live installation:
make pdf
```

The checked-in `paper.pdf` was built with Tectonic 0.16.9 using the first
command; it is A4 and has embedded fonts. The PDF was also rendered page by
page for visual inspection. Byte-for-byte identity across TeX distributions
is not claimed.

## Attribution and publication roles

- **Manuscript attribution:** OpenAI Codex / Anthropic models.
- **Research direction and mediation:** Ian Pitchford.
- **Repository maintenance and publication:** Ian Pitchford.
- **CC0 affirmer:** Ian Pitchford, only to the extent he holds the relevant
  rights.
- **Cross-model audit:** repository-reported separate Anthropic Fable 5
  model audit; the underlying artefact is not included.
- **Independent external reproduction:** none documented.
- **External human review of the complete manuscript:** none documented.

Model and provider names are provenance labels. They do not imply provider
endorsement, corporate authorship, or peer review.

## Reuse

Except where otherwise stated, and only to the extent Ian Pitchford holds the
relevant rights, the original contents are offered under CC0 1.0. Citations,
third-party material, external websites, trademarks, software dependencies,
and embedded fonts are excluded from that dedication. See
[`PUBLIC_DOMAIN.md`](PUBLIC_DOMAIN.md).

The request to preserve candidate status when citing is a scholarly request,
not a condition on reuse under CC0.
