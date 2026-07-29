<!-- SPDX-License-Identifier: CC0-1.0 -->

# Replay and build receipt

## Release identity

- **Title:** *Exotic affine three-spheres and the quadratic-cubic obstruction in binary-form factorisation spaces*
- **Status:** unrefereed candidate manuscript
- **Version:** 0.1.1
- **Candidate tag:** `v0.1.1`
- **Manuscript date:** 27 July 2026
- **First public candidate release:** 28 July 2026
- **Citation-robustness release:** 28 July 2026
- **Receipt generated:** 2026-07-28T19:16:45Z
- **Foundation paper:** public commit `38bb6c2054fd1e231233ee9c1bbd8ebf7b666685` of `ipitchford/degree-difference-affine-slices`
- **Supplied archive SHA-256:** `eb519d08747e8354862f14eb62da4133e2863198fee8e3f0a9ed3eec49d1e6ea`

## Version 0.1.1 archival identity

- **Exact version DOI:** [10.5281/zenodo.21653108](https://doi.org/10.5281/zenodo.21653108)
- **Concept DOI:** [10.5281/zenodo.21647606](https://doi.org/10.5281/zenodo.21647606)
- **Record:** [https://zenodo.org/records/21653108](https://zenodo.org/records/21653108)
- **Archive:** `exotic-affine-spheres-quadratic-cubic-0.1.1.zip`
- **Published:** `2026-07-29T09:23:27.388249+00:00`
- **Archive SHA-256:** `de92abd2033cf65a2412cb070edd388ae2c3fd0d85a08660954d45408343d737`

The reserved exact DOI and tag are sealed into the archive. The archive cannot
contain its own final SHA-256 or publication timestamp without changing
itself. The values above were therefore added to `main` after an
unauthenticated Zenodo download matched the local ZIP at MD5, SHA-256 and byte
count and the documented fresh-extraction replay passed. Tag `v0.1.1` was not
moved.

## Previous v0.1-candidate archival addendum

Added after the original replay to record the subsequently published Zenodo
archive. This is publication metadata, not a new verification replay, and it
does not change the recorded release checks or assurance class.

- **Published:** `2026-07-28T14:04:46.086672+00:00`
- **Exact candidate version DOI:** [10.5281/zenodo.21647607](https://doi.org/10.5281/zenodo.21647607)
- **Concept DOI for all versions:** [10.5281/zenodo.21647606](https://doi.org/10.5281/zenodo.21647606)
- **Record:** [https://zenodo.org/records/21647607](https://zenodo.org/records/21647607)
- **Deposited file:** `exotic-affine-spheres-quadratic-cubic-0.1-candidate.zip`
- **Deposited file SHA-256:** `0f9ccc6d79944d3afc7ac1d6b54338a4eeaa4961c78af1d2c7ac406db4f1ffa0`

This SHA-256 identifies the immutable Zenodo ZIP. It is intentionally distinct
from the supplied source-archive hash above. Later repository-only DOI metadata
commits are not contained in the deposited ZIP.

## Recorded environment

- Python: 3.13.5
- SymPy: 1.14.0
- NumPy: 2.3.5
- mpmath: 1.3.0
- macOS 26.5.2, arm64
- Tectonic: 0.16.9
- qpdf: 12.3.2
- pdfinfo: 26.01.0

## Verification replay

From the release root:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
make PYTHON=.venv/bin/python verify
```

The final command:

1. reruns the verifier into `build/generated/`;
2. compares its standard output byte-for-byte with `verification_output.txt`;
3. compares all three generated CSVs byte-for-byte with the checked-in tables;
4. requires optimized mode to fail closed with the expected diagnostic;
5. runs known resultant fixtures and a point-count formula ablation; and
6. verifies the immutable WordPress snapshot, required comment identities,
   source links and paper permalinks;
7. proves that every manuscript byte before the bibliography matches
   `v0.1-candidate`; and
8. verifies `MANIFEST.sha256`.

The separate release-time command

```sh
make PYTHON=.venv/bin/python citation-live
```

confirmed all three load-bearing comments through the complete replies API,
their individual v1.1 and v2 APIs, the rendered page, and `replytocom`
routes. It also fetched all requested ecosystem sources. The exact route
results are in `citation_verification_receipt.json`.

The candidate-release replay completed successfully in about 12 seconds on
the recorded Mac environment. Runtime is descriptive, not a performance
guarantee.

## PDF rebuild and inspection

```sh
make TECTONIC=tectonic pdf-tectonic
qpdf --check build/paper.pdf
pdftoppm -png -r 200 build/paper.pdf rendered-page
```

The released PDF contains 13 A4 pages. The final Tectonic build completed
without unresolved references. The PDF opens successfully, is unencrypted,
passes `qpdf --check`, and contains embedded, subset fonts. Text extraction
succeeded, and every page was rendered and visually inspected for clipping,
overlap, black squares, and broken glyphs. The local `make pdf` target
requires a complete TeX Live installation; the installed TinyTeX lacked
`mathtools`, so it was not used for the release PDF. Byte-for-byte PDF
identity across TeX distributions is not claimed.

## Core artefact hashes

| File | SHA-256 |
|---|---|
| `paper.pdf` | `de4d8bf61c5cef43af833e6273cee1aebb8e717d4284de00e8d9045ecf65c43a` |
| `paper.tex` | `74cbe63682acf8a168fc9a808a754767859cb60364d8f46569b032909726c156` |
| `verify_paper.py` | `bd4a2854a7d0cca7e9d899116c7dfdda5ec1b0138b7d97863c82b033dbace57d` |
| `verification_output.txt` | `8ffca6118980a5e4ababb68ef7770edf42c69e937b5d5430d792def53c1e78f1` |
| `test_controls.py` | `e3675143b497b1b60c0a5e8a59ed240a5411c36cb10ea7a90cc8750848a30c9c` |
| `negative_control_output.txt` | `95995a6b974caa8c68c2949c6bf7c4246238685c1f5bcb0bbc33d7109a0cfd66` |
| `thread_snapshot_2026-07-28.json` | `e2e099869b2bc94e7e17c5691429f97c44f08f52474461cf2cb1729a0d86bf24` |
| `verify_citation_snapshot.py` | `3dd13c05decb93909d472fddb04b69dcbedaa802c64eb00cc551450547771cec` |
| `citation_verification_receipt.json` | `1f2e2d168f2366f36e0b45e650c62492b597e3e1e5253e1a8bcbc6978449069c` |

The full release is bound by `MANIFEST.sha256`.

## Assurance boundary

A successful replay establishes agreement with the encoded exact identities,
finite-field enumerations, recorded tables, and controls. It does not
constitute independent external reproduction, peer review, formal
verification of the geometric proofs, or a complete novelty determination.
See `STATUS.md`, `ASSURANCE.md`, and `AI_INDEX.md`.
