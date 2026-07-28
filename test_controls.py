#!/usr/bin/env python3
# SPDX-License-Identifier: CC0-1.0
"""Positive fixtures and a semantic ablation control for the verifier."""

from __future__ import annotations

from verify_paper import (
    d2_condition,
    direct_census,
    k_count,
    product_of_linears,
    projective_points,
    resultant_23,
    z_condition,
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def main() -> None:
    require(
        resultant_23((1, 0, 0), (0, 0, 0, 1), 5) != 0,
        "known-coprime resultant fixture was rejected",
    )
    require(
        resultant_23((1, 0, 0), (1, 0, 0, 0), 5) == 0,
        "known-common-factor resultant fixture was accepted",
    )

    q = 2
    quadratics = projective_points(3, q)
    lines = projective_points(2, q)
    functionals, direct_counts = direct_census(q)
    correct_mismatches = 0
    ablated_mismatches = 0

    for ell, direct in zip(functionals, direct_counts):
        k = k_count(ell, quadratics, q)
        d2 = sum(d2_condition(ell, a_form, q) for a_form in quadratics)
        d1 = 0
        z_count = 0
        for p_line in lines:
            for q_line in lines:
                a_form = product_of_linears(p_line, q_line, q)
                d1 += d2_condition(ell, a_form, q)
                z_count += z_condition(ell, p_line, q_line, q)

        predicted = (
            q**5
            - q**3
            - q**3 * k
            + q * (d2 - d1)
            + q**2 * z_count
        )
        ablated = q**5 - q**3 * k + q * (d2 - d1) + q**2 * z_count
        correct_mismatches += predicted != direct
        ablated_mismatches += ablated != direct

    require(correct_mismatches == 0, "the unmodified q=2 formula did not replay")
    require(
        ablated_mismatches > 0,
        "semantic ablation failed: omitting -q^3 produced no mismatch",
    )
    print("Positive resultant fixtures passed.")
    print(
        "Semantic ablation passed: omitting -q^3 was rejected "
        f"for {ablated_mismatches} of {len(functionals)} q=2 functionals."
    )


if __name__ == "__main__":
    main()
