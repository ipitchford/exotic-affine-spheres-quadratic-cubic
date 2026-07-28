#!/usr/bin/env python3
# SPDX-License-Identifier: CC0-1.0
r"""Exact checks supporting the exotic-sphere and quadratic--cubic paper.

The script runs seven groups of checks:

1. The transverse linear-quadratic slice is an A^1-torsor over A^2\{0};
   it computes local sections and the reduced Cech class
       (-a^3 + a^2 b^2 - b^3)/(a^4 b^4).
2. A concrete generic quintic functional satisfies the open conditions used
   in the generic quadratic-cubic calculation: catalecticant rank 3,
   a reduced length-4 D2 locus, a reduced length-8 D1 locus, and empty Z.
3. For q=2,3,5,7, it exhausts every F_q-rational quintic functional and
   every projective quadratic-cubic pair, then checks the point-count identity
       #X_l = q^5-q^3-q^3#K + q(#D2-#D1) + q^2#Z.
4. For the witness functional it performs an out-of-sample direct count over F_11.
5. It checks the characteristic-3 reduction, Jacobian, collision, and
   Artin--Schreier restriction.
6. For q=3,5,7,11,13, it checks the marked-simple-root first-moment identity
   for the tangent cubic family.
7. It writes machine-readable census tables used in the appendix.

Requires Python 3, SymPy and NumPy. No network access or random choices are used.
"""

from __future__ import annotations

import csv
import argparse
from collections import Counter
from itertools import product
from pathlib import Path
from typing import Iterable, Sequence

import numpy as np
import sympy as sp

HERE = Path(__file__).resolve().parent

if not __debug__:
    raise RuntimeError("verification is disabled by Python -O; rerun without optimization")


def check_transverse_torsor() -> None:
    a, b = sp.symbols("a b", nonzero=True)

    # Direction of the affine-line fibre in (c,d,e).
    v = sp.Matrix((-a * b**2, a**3 - b**3, a**2 * b))

    # Sections on D(a) and D(b), respectively.
    s_a = sp.Matrix(
        (
            (a**3 - a * b + b**3) / a**4,
            -(a - b**2) * b**2 / a**5,
            (a - b**2) / a**3,
        )
    )
    s_b = sp.Matrix(
        (
            (b - a**2) / b**3,
            -(b - a**2) * a**2 / b**5,
            (b**3 - a * b + a**3) / b**4,
        )
    )

    def resultant_equation(s: sp.Matrix) -> sp.Expr:
        c, d, e = s
        return sp.factor(a**2 * e - a * b * d + b**2 * c)

    def slice_equation(s: sp.Matrix) -> sp.Expr:
        c, _, e = s
        return sp.factor(a * c + b * e)

    assert resultant_equation(s_a) == 1
    assert resultant_equation(s_b) == 1
    assert slice_equation(s_a) == 1
    assert slice_equation(s_b) == 1

    numerator = a**6 - a**4 * b + a**3 * b**3 - a * b**4 + b**6
    transition = numerator / (a**5 * b**5)
    assert all(sp.factor(x) == 0 for x in (s_b - s_a - transition * v))

    # Remove the two chart-regular terms a/b^5 and b/a^5.
    reduced = -1 / (a * b**4) + 1 / (a**2 * b**2) - 1 / (a**4 * b)
    target = (-a**3 + a**2 * b**2 - b**3) / (a**4 * b**4)
    assert sp.factor(reduced - target) == 0

    # Independence of the two affine-linear equations in (c,d,e).
    minors = (a**2 * b, b**3 - a**3, -a * b**2)
    # The first and third minors force a=0 or b=0; the middle then forces both.
    minor_basis = sp.groebner(minors, a, b, order="lex")
    assert minor_basis.contains(a**4)
    assert minor_basis.contains(b**4)

    # Dubouloz--Finston normal form for p/(a^4 b^4).
    p_num = -a**3 + a**2 * b**2 - b**3
    assert sp.Poly(p_num, a, b).degree(a) < 4
    assert sp.Poly(p_num, a, b).degree(b) < 4
    assert sp.Poly(p_num, a, b).total_degree() == 4 < 6
    assert sp.rem(p_num, a, domain=sp.QQ[b]) != 0
    assert sp.rem(p_num, b, domain=sp.QQ[a]) != 0

    print("[OK] transverse torsor sections, independence minors, and Cech class")
    print("     class = (-a^3 + a^2*b^2 - b^3)/(a^4*b^4)")


def generic_quintic_checks() -> None:
    # Explicit witness for the nonempty generic open stratum.
    ell = (1, -3, -4, 2, 0, 4)
    u, v, w = sp.symbols("u v w")
    a, b, c, d = sp.symbols("a b c d")

    catalecticant = sp.Matrix([[ell[i + j] for j in range(3)] for i in range(4)])
    assert catalecticant.rank() == 3

    # D2 = {A : ell(A^2 V1)=0} in P(V2).
    d2_0 = (
        ell[0] * u**2
        + 2 * ell[1] * u * v
        + ell[2] * (v**2 + 2 * u * w)
        + 2 * ell[3] * v * w
        + ell[4] * w**2
    )
    d2_1 = (
        ell[1] * u**2
        + 2 * ell[2] * u * v
        + ell[3] * (v**2 + 2 * u * w)
        + 2 * ell[4] * v * w
        + ell[5] * w**2
    )

    # This witness has no D2 point on u=0; all four lie in u=1.
    inf_d2 = sp.groebner(
        [sp.expand(d2_0.subs({u: 0, w: 1})), sp.expand(d2_1.subs({u: 0, w: 1}))],
        v,
        order="lex",
    )
    assert inf_d2.contains(sp.Integer(1))
    assert not (
        d2_0.subs({u: 0, v: 1, w: 0}) == 0
        and d2_1.subs({u: 0, v: 1, w: 0}) == 0
    )

    f2 = sp.Poly(d2_0.subs(u, 1), v, w, domain=sp.QQ)
    g2 = sp.Poly(d2_1.subs(u, 1), v, w, domain=sp.QQ)
    res2 = sp.Poly(sp.resultant(f2.as_expr(), g2.as_expr(), w), v, domain=sp.QQ)
    assert sp.gcd(f2, g2).total_degree() == 0
    assert res2.degree() == 4
    assert sp.gcd(res2, res2.diff()).degree() == 0
    jac2 = sp.diff(f2.as_expr(), v) * sp.diff(g2.as_expr(), w) - sp.diff(
        f2.as_expr(), w
    ) * sp.diff(g2.as_expr(), v)
    assert sp.groebner([f2.as_expr(), g2.as_expr(), jac2], v, w, order="lex").contains(
        sp.Integer(1)
    )

    # D1 is the ordered-root pullback of D2 to P1 x P1.
    p2 = (a**2, 2 * a * b, b**2)
    q2 = (c**2, 2 * c * d, d**2)
    quartic = [sp.Integer(0)] * 5
    for i, pi in enumerate(p2):
        for j, qj in enumerate(q2):
            quartic[i + j] += pi * qj
    d1_0 = sp.expand(sum(ell[i] * quartic[i] for i in range(5)))
    d1_1 = sp.expand(sum(ell[i + 1] * quartic[i] for i in range(5)))

    # This witness has all eight D1 points in the chart a=c=1.
    for substitutions, variables in (
        ({a: 0, b: 1, c: 1}, (d,)),
        ({a: 1, c: 0, d: 1}, (b,)),
        ({a: 0, b: 1, c: 0, d: 1}, ()),
    ):
        polys = [sp.expand(d1_0.subs(substitutions)), sp.expand(d1_1.subs(substitutions))]
        if variables:
            assert sp.groebner(polys, *variables, order="lex").contains(sp.Integer(1))
        else:
            assert not all(poly == 0 for poly in polys)

    f1 = sp.Poly(d1_0.subs({a: 1, c: 1}), b, d, domain=sp.QQ)
    g1 = sp.Poly(d1_1.subs({a: 1, c: 1}), b, d, domain=sp.QQ)
    res1 = sp.Poly(sp.resultant(f1.as_expr(), g1.as_expr(), d), b, domain=sp.QQ)
    assert sp.gcd(f1, g1).total_degree() == 0
    assert res1.degree() == 8
    assert sp.gcd(res1, res1.diff()).degree() == 0
    jac1 = sp.diff(f1.as_expr(), b) * sp.diff(g1.as_expr(), d) - sp.diff(
        f1.as_expr(), d
    ) * sp.diff(g1.as_expr(), b)
    assert sp.groebner([f1.as_expr(), g1.as_expr(), jac1], b, d, order="lex").contains(
        sp.Integer(1)
    )

    # Z = {(p,q): ell(L_p^2 L_q V2)=0}; verify it is empty in all four charts.
    cubic = [sp.Integer(0)] * 4
    p2 = (a**2, 2 * a * b, b**2)
    q1 = (c, d)
    for i, pi in enumerate(p2):
        for j, qj in enumerate(q1):
            cubic[i + j] += pi * qj
    z_eqs = [
        sp.expand(sum(ell[i + shift] * cubic[i] for i in range(4)))
        for shift in range(3)
    ]
    for p_chart in (0, 1):
        for q_chart in (0, 1):
            substitutions = ({a: 1} if p_chart == 0 else {a: 0, b: 1}) | (
                {c: 1} if q_chart == 0 else {c: 0, d: 1}
            )
            variables = []
            if p_chart == 0:
                variables.append(b)
            if q_chart == 0:
                variables.append(d)
            polys = [sp.expand(eq.subs(substitutions)) for eq in z_eqs]
            if variables:
                assert sp.groebner(polys, *variables, order="lex").contains(sp.Integer(1))
            else:
                assert not all(poly == 0 for poly in polys)

    print("[OK] explicit generic quintic witness ell=(1,-3,-4,2,0,4)")
    print("     catalecticant rank 3; #D2=4; #D1=8; Z=empty over C")


def projective_points(vector_dimension: int, q: int) -> list[tuple[int, ...]]:
    """Canonical representatives of P^{vector_dimension-1}(F_q)."""
    points: list[tuple[int, ...]] = []
    for first_nonzero in range(vector_dimension):
        prefix = (0,) * first_nonzero + (1,)
        for tail in product(range(q), repeat=vector_dimension - first_nonzero - 1):
            points.append(prefix + tail)
    return points


def determinant_mod(matrix: Sequence[Sequence[int]], q: int) -> int:
    work = [[entry % q for entry in row] for row in matrix]
    determinant = 1
    n = len(work)
    for column in range(n):
        pivot = next((row for row in range(column, n) if work[row][column] % q), None)
        if pivot is None:
            return 0
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            determinant = -determinant
        pivot_value = work[column][column] % q
        determinant = determinant * pivot_value % q
        inverse = pow(pivot_value, -1, q)
        for row in range(column + 1, n):
            if work[row][column] % q:
                factor = work[row][column] * inverse % q
                for j in range(column, n):
                    work[row][j] = (work[row][j] - factor * work[column][j]) % q
    return determinant % q


def resultant_23(a_form: Sequence[int], b_form: Sequence[int], q: int) -> int:
    a0, a1, a2 = a_form
    b0, b1, b2, b3 = b_form
    sylvester = (
        (a0, a1, a2, 0, 0),
        (0, a0, a1, a2, 0),
        (0, 0, a0, a1, a2),
        (b0, b1, b2, b3, 0),
        (0, b0, b1, b2, b3),
    )
    return determinant_mod(sylvester, q)


def multiply_23(a_form: Sequence[int], b_form: Sequence[int], q: int) -> tuple[int, ...]:
    a0, a1, a2 = a_form
    b0, b1, b2, b3 = b_form
    return tuple(
        value % q
        for value in (
            a0 * b0,
            a0 * b1 + a1 * b0,
            a0 * b2 + a1 * b1 + a2 * b0,
            a0 * b3 + a1 * b2 + a2 * b1,
            a1 * b3 + a2 * b2,
            a2 * b3,
        )
    )


def canonical_projective(vector: Sequence[int], q: int) -> tuple[int, ...]:
    for value in vector:
        if value % q:
            inverse = pow(value % q, -1, q)
            return tuple(entry * inverse % q for entry in vector)
    raise ValueError("zero vector has no projective class")


def d2_condition(ell: Sequence[int], a_form: Sequence[int], q: int) -> bool:
    u, v, w = a_form
    square = (u * u, 2 * u * v, v * v + 2 * u * w, 2 * v * w, w * w)
    first = sum(ell[i] * square[i] for i in range(5)) % q
    second = sum(ell[i + 1] * square[i] for i in range(5)) % q
    return first == 0 and second == 0


def product_of_linears(p: Sequence[int], q_point: Sequence[int], modulus: int) -> tuple[int, int, int]:
    a, b = p
    c, d = q_point
    return (a * c % modulus, (a * d + b * c) % modulus, b * d % modulus)


def z_condition(ell: Sequence[int], p: Sequence[int], q_point: Sequence[int], modulus: int) -> bool:
    a, b = p
    c, d = q_point
    cubic = (
        a * a * c,
        a * a * d + 2 * a * b * c,
        2 * a * b * d + b * b * c,
        b * b * d,
    )
    values = [
        sum(ell[i + shift] * cubic[i] for i in range(4)) % modulus
        for shift in range(3)
    ]
    return all(value == 0 for value in values)


def k_count(ell: Sequence[int], quadratics: Iterable[Sequence[int]], q: int) -> int:
    count = 0
    for a_form in quadratics:
        values = [sum(ell[i + j] * a_form[j] for j in range(3)) % q for i in range(4)]
        count += all(value == 0 for value in values)
    return count


def direct_census(q: int) -> tuple[list[tuple[int, ...]], list[int]]:
    quadratics = projective_points(3, q)
    cubics = projective_points(4, q)
    functionals = projective_points(6, q)

    product_weights: Counter[tuple[int, ...]] = Counter()
    good_pairs = 0
    for a_form in quadratics:
        for b_form in cubics:
            if resultant_23(a_form, b_form, q):
                product_weights[canonical_projective(multiply_23(a_form, b_form, q), q)] += 1
                good_pairs += 1

    products = np.array(list(product_weights.keys()), dtype=np.int64)
    weights = np.array(list(product_weights.values()), dtype=np.int64)
    ell_matrix = np.array(functionals, dtype=np.int64)

    counts: list[int] = []
    for start in range(0, len(ell_matrix), 256):
        dot_products = ell_matrix[start : start + 256] @ products.T % q
        excluded = (dot_products == 0) @ weights
        counts.extend((good_pairs - excluded).tolist())
    return functionals, counts


def finite_field_census(output_dir: Path) -> None:
    summary_rows: list[dict[str, int]] = []
    distribution_rows: list[dict[str, int]] = []

    for q in (2, 3, 5, 7):
        quadratics = projective_points(3, q)
        lines = projective_points(2, q)
        functionals, direct_counts = direct_census(q)
        mismatches = 0
        histogram: Counter[int] = Counter()

        for ell, direct in zip(functionals, direct_counts):
            k = k_count(ell, quadratics, q)
            d2 = sum(d2_condition(ell, a_form, q) for a_form in quadratics)
            d1 = 0
            z = 0
            for p in lines:
                for q_point in lines:
                    a_form = product_of_linears(p, q_point, q)
                    d1 += d2_condition(ell, a_form, q)
                    z += z_condition(ell, p, q_point, q)

            predicted = q**5 - q**3 - q**3 * k + q * (d2 - d1) + q**2 * z
            mismatches += predicted != direct
            histogram[direct] += 1

        assert mismatches == 0
        summary_rows.append(
            {
                "q": q,
                "projective_functionals": len(functionals),
                "minimum_X_points": min(histogram),
                "maximum_X_points": max(histogram),
                "affine_5_points": q**5,
                "functionals_with_q5_points": histogram.get(q**5, 0),
                "formula_mismatches": mismatches,
            }
        )
        for point_count, multiplicity in sorted(histogram.items()):
            distribution_rows.append(
                {"q": q, "X_point_count": point_count, "number_of_functionals": multiplicity}
            )

        print(
            f"[OK] q={q}: {len(functionals)} functionals; "
            f"range {min(histogram)}..{max(histogram)}; q^5={q**5}; no formula mismatch"
        )

    with (output_dir / "quadratic_cubic_census_summary.csv").open(
        "w", newline=""
    ) as handle:
        writer = csv.DictWriter(
            handle, fieldnames=summary_rows[0].keys(), lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(summary_rows)

    with (output_dir / "quadratic_cubic_census_distribution.csv").open(
        "w", newline=""
    ) as handle:
        writer = csv.DictWriter(
            handle, fieldnames=distribution_rows[0].keys(), lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(distribution_rows)



def direct_count_for_functional(ell: Sequence[int], q: int) -> int:
    """Count projective complement points for one functional."""
    total = 0
    for a_form in projective_points(3, q):
        for b_form in projective_points(4, q):
            if not resultant_23(a_form, b_form, q):
                continue
            product_form = multiply_23(a_form, b_form, q)
            if sum(ell[i] * product_form[i] for i in range(6)) % q:
                total += 1
    return total


def out_of_sample_witness() -> None:
    q = 11
    ell = tuple(value % q for value in (1, -3, -4, 2, 0, 4))
    quadratics = projective_points(3, q)
    lines = projective_points(2, q)

    k = k_count(ell, quadratics, q)
    d2 = sum(d2_condition(ell, a_form, q) for a_form in quadratics)
    d1 = 0
    z_count = 0
    for p_line in lines:
        for q_line in lines:
            a_form = product_of_linears(p_line, q_line, q)
            d1 += d2_condition(ell, a_form, q)
            z_count += z_condition(ell, p_line, q_line, q)

    direct = direct_count_for_functional(ell, q)
    predicted = q**5 - q**3 - q**3 * k + q * (d2 - d1) + q**2 * z_count
    assert (k, d2, d1, z_count) == (0, 2, 2, 0)
    assert direct == predicted == 159_720
    print(
        "[OK] q=11 witness: #K=0, #D2=2, #D1=2, #Z=0; "
        "#X=159720=11^5-11^3"
    )


def mod_expr(expr: sp.Expr, modulus: int) -> sp.Expr:
    expr = sp.expand(expr)
    symbols = sorted(expr.free_symbols, key=str)
    if not symbols:
        return sp.Integer(int(expr) % modulus)
    return sp.Poly(expr, *symbols, modulus=modulus).as_expr()


def characteristic_three_checks() -> None:
    x, y, z = sp.symbols("x y z")
    f1 = (1 + x * y) ** 3 * z + y**2 * (1 + x * y)
    f2 = y
    f3 = -x - x**3 * z
    mapping = sp.Matrix((f1, f2, f3))
    jacobian = mapping.jacobian((x, y, z)).det()
    assert mod_expr(jacobian - 1, 3) == 0

    expanded_target = x**3 * y**3 * z + x * y**3 + y**2 + z
    assert mod_expr(f1 - expanded_target, 3) == 0

    images = []
    for x_value in (0, 1, 2):
        image = tuple(
            int(sp.Integer(component.subs({x: x_value, y: 0, z: 2})) % 3)
            for component in mapping
        )
        images.append(image)
    assert images == [(2, 0, 0)] * 3

    restricted = tuple(mod_expr(component.subs({y: 0, z: 2}), 3) for component in mapping)
    assert restricted[0] == 2
    assert restricted[1] == 0
    assert mod_expr(restricted[2] - (x**3 - x), 3) == 0

    print("[OK] characteristic 3: determinant 1, collision, and x^3-x restriction")


def simple_roots_in_tangent_family(u: int, v: int, w: int, q: int) -> int:
    count = 0
    for t in range(q):
        value = (u * t**3 + t**2 + v * t + w) % q
        derivative = (3 * u * t**2 + 2 * t + v) % q
        if value == 0 and derivative != 0:
            count += 1
    # [1:0] is a root exactly when u=0. Its multiplicity is one because
    # the coefficient of X^2Y is fixed to 1.
    if u % q == 0:
        count += 1
    return count


def root_statistics(output_dir: Path) -> None:
    rows: list[dict[str, int]] = []
    for q in (3, 5, 7, 11, 13):
        histogram: Counter[int] = Counter()
        total = 0
        for u, v, w in product(range(q), repeat=3):
            number = simple_roots_in_tangent_family(u, v, w, q)
            histogram[number] += 1
            total += number
        assert set(histogram) <= {0, 1, 3}
        assert total == q**3
        assert histogram[0] == 2 * histogram[3]
        rows.append(
            {
                "q": q,
                "sum_of_rational_simple_roots": total,
                "q_cubed": q**3,
                "cubics_with_0_simple_roots": histogram[0],
                "cubics_with_1_simple_root": histogram[1],
                "cubics_with_3_simple_roots": histogram[3],
            }
        )
        print(f"[OK] q={q}: sum of rational simple roots = {total} = q^3")

    with (output_dir / "tangent_simple_root_statistics.csv").open(
        "w", newline=""
    ) as handle:
        writer = csv.DictWriter(
            handle, fieldnames=rows[0].keys(), lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(rows)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Replay the manuscript's encoded exact checks."
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=HERE,
        help="directory for generated CSV evidence (default: script directory)",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    output_dir = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    check_transverse_torsor()
    generic_quintic_checks()
    finite_field_census(output_dir)
    out_of_sample_witness()
    characteristic_three_checks()
    root_statistics(output_dir)
    print("All encoded checks passed.")


if __name__ == "__main__":
    main()
