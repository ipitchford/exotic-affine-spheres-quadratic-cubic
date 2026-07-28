<!-- SPDX-License-Identifier: CC0-1.0 -->

# Sources and source-specific credit

## Foundation paper

OpenAI Codex / Anthropic models. (2026). *The degree-difference principle and
affine slices of binary-form factorisation spaces* (version 0.1-candidate,
commit `38bb6c2054fd1e231233ee9c1bbd8ebf7b666685`).
https://github.com/ipitchford/degree-difference-affine-slices/commit/38bb6c2054fd1e231233ee9c1bbd8ebf7b666685

Used for the determinant identity, adjacent-degree normalisation, cubic
contact orbits, tangent and osculating slice identifications, explicit Keller
map, and marked-simple-root model.

Accessed 28 July 2026.

## Exotic affine geometry

Dubouloz, A., & Finston, D. R. (2014). On exotic affine 3-spheres. *Journal
of Algebraic Geometry, 23*(3), 445–469.
https://doi.org/10.1090/S1056-3911-2014-00612-3
Preprint: https://arxiv.org/abs/1106.2900

Used for the normal form `X(m,n,p)`, differentiable triviality of additive
bundles over the punctured plane, and Theorem 2.5's intrinsic de Rham
non-isomorphism criterion.

Accessed 28 July 2026.

## Public contemporaneous discussion

Speyer, D. (2026, 20–27 July). *The new counterexample to the Jacobian
conjecture* [Blog post and comments by S. Mondal, W. Sawin, Skooi, and
others]. Secret Blogging Seminar.
https://sbseminar.wordpress.com/2026/07/20/the-new-counterexample-to-the-jacobian-conjecture/

The thread state used for this release was fetched from the WordPress public
API:
https://public-api.wordpress.com/rest/v1.1/sites/1217555/posts/7032/replies/?number=100

The rendered page state is **cache-volatile**. The committed
[`thread_snapshot_2026-07-28.json`](thread_snapshot_2026-07-28.json), at
SHA-256
`e2e099869b2bc94e7e17c5691429f97c44f08f52474461cf2cb1729a0d86bf24`,
is the authoritative record of the 41-reply thread state observed for this
release. Live API and rendered-page routes are corroborative. A single live
not-found result triggers multi-route confirmation; it is not treated as
evidence that a cited comment is absent.

Specific antecedent replies:

- [Skooi, comment 27960](https://sbseminar.wordpress.com/2026/07/20/the-new-counterexample-to-the-jacobian-conjecture/#comment-27960)
  gives the complete class-group and unit exclusion in the `(1,d-1)` column
  for `d >= 4`, including the reducible-boundary case, and states it in any
  characteristic.
- [Shubhodip Mondal, comment 27965](https://sbseminar.wordpress.com/2026/07/20/the-new-counterexample-to-the-jacobian-conjecture/#comment-27965)
  indicates the Picard-group necessity `|a-b|=1` and reports GPT-assisted
  finite-field evidence against `m=2`, while explicitly saying the argument
  had not been checked carefully.
- [David Speyer, 21 July 2026 at 15:10, comment 27968](https://sbseminar.wordpress.com/2026/07/20/the-new-counterexample-to-the-jacobian-conjecture/#comment-27968)
  confirms Skooi's class-group observation and records the expectation that
  cases with both factor degrees greater than one fail because their fibres
  are complements of many hyperplanes.

Credit: Will Sawin reported the symmetric-product formulation arising from a
ChatGPT exchange prompted by Andy Jiang; Skooi discussed class-group and
marked-root ideas; Shubhodip Mondal reported the GPT-assisted finite-field
indication for the `m=2` successor; David Speyer then recorded the expectation
that cases with both factor degrees greater than one fail. This repository
does not infer priority beyond those explicit public statements.

Accessed 28 July 2026.

The snapshot reproduces third-party comments for provenance and scrutiny. It
is not offered under this repository's CC0 dedication; each contributor
retains whatever rights apply to their comment.

Tao, T. (2026, 21 July). *A digestion of the Jacobian conjecture
counterexample*. What's New.
https://terrytao.wordpress.com/2026/07/21/a-digestion-of-the-jacobian-conjecture-counterexample/

Used for contemporaneous context only.

Accessed 28 July 2026.

## Contemporaneous ecosystem — context only

These sources document the rapidly developing July 2026 ecosystem. They are
not load-bearing evidence for the manuscript's theorems, and inclusion here
does not imply endorsement, independence, priority, or peer review.

| Source | Verified description |
|---|---|
| [Alexis Gallagher, Zenodo record 21479195](https://zenodo.org/records/21479195) and [interactive explainer](https://jacobianfun.org/jacobian-explained) | *An infinite family of counterexamples to the Jacobian Conjecture in dimension three: every generic fiber degree \(n\ge3\) occurs*; DOI `10.5281/zenodo.21479195` |
| [David E. Speyer, tangent-sweep note](https://sbseminar.wordpress.com/wp-content/uploads/2026/07/jacobiantangentsweep.pdf) | *The Geometry and Structure of Gallagher's Counterexamples to the Jacobian Conjecture*; inspected PDF SHA-256 `c0ff747adf69e8c76408764d2edfc6c2c44c99da749305234bb41f878f535e18` |
| [Jake Levinson](https://levjake.wordpress.com/2026/07/22/the-jacobian-conjecture-counterexample/) | *The Jacobian conjecture counterexample, via classical projective geometry*, 22 July 2026 |
| [Rémy van Dobben de Bruyn](https://lovelylittlelemmas.rjprojects.net/a-nearly-coordinate-free-counterexample-to-the-jacobian-conjecture/) | *A nearly coordinate-free counterexample to the Jacobian conjecture*, 23 July 2026 |
| [Daniel Litt](https://x.com/littmath/status/2079353531430289734) | 20 July 2026 post describing iterated affine-line-bundle geometry; also linked by Ravi Vakil in thread comment 27958 |
| [Lior Silberman, comment 27956](https://sbseminar.wordpress.com/2026/07/20/the-new-counterexample-to-the-jacobian-conjecture/#comment-27956) | Odd-characteristic observation and characteristic-2 question for the separable Jacobian conjecture |
| [Guowu Meng and Liang Yang, arXiv:2607.22198](https://arxiv.org/abs/2607.22198) | *A five-variable counterexample to the Hessian conjecture, and the low-dimensional status of the Jacobian and Hessian conjectures* |
| [Christopher D. Long, arXiv:2607.19012](https://arxiv.org/abs/2607.19012) | *Counterexamples to the xz-Conjecture and the Mathieu Conjecture for SU(2)* |

All listed endpoints were fetched successfully on 28 July 2026. The
machine-readable release-time route results are recorded in
`citation_verification_receipt.json`.

## Positive characteristic and grading

Adjamagbo, K. (1995). On separable algebras over a U.F.D. and the Jacobian
conjecture in any characteristic. In A. van den Essen (Ed.), *Automorphisms
of Affine Spaces* (pp. 89–103). Kluwer Academic Publishers.
https://doi.org/10.1007/978-94-015-8555-2_5

Huq-Kuruvilla, I. (2026). *An explicit characteristic-2 counterexample to the
separable Jacobian conjecture* (arXiv:2607.20968).
https://arxiv.org/abs/2607.20968

Shaska, T. (2026). *Graded Keller maps and the Jacobian Conjecture*
(arXiv:2607.20210).
https://arxiv.org/abs/2607.20210

The three positive-characteristic and grading sources above were accessed
28 July 2026.

## Hodge theory

Peters, C. A. M., & Steenbrink, J. H. M. (2008). *Mixed Hodge Structures*.
Springer. https://doi.org/10.1007/978-3-540-77017-6

Used as a standard reference for the Hodge–Deligne polynomial and its leading
term.

Accessed 28 July 2026.
