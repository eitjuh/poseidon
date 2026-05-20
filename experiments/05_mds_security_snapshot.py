"""
Experiment 5 — MDS matrix security checks (Poseidon paper algorithms 1–3).

Mirrors the analysis in poseidon-tools/tests for Plonky3 circulant matrices.
Relevant to the STG research problem on non-MDS partial-round layers.
"""

from __future__ import annotations

from poseidon.mds_matrix import (
    _algorithm_1,
    _algorithm_2,
    _check_minpoly,
    generate_circulant_mds_matrix,
    generate_mds_matrix,
)

from lib.params import KOALABEAR_P
from lib.plonky3_vectors import _reference_test_module


def _report(name: str, matrix: list[list[int]]) -> None:
    t = len(matrix)
    p = KOALABEAR_P
    a1 = _algorithm_1(matrix, t, p)
    a2 = _algorithm_2(matrix, t, p)
    mp = _check_minpoly(matrix, t, p)
    # Algorithm 3 loops M^r for r=2..4t — skip in quick experiments (see poseidon-tools tests)
    print(f"\n{name} (t={t}):")
    print(f"  Algorithm 1 (no subspace trail type 1): {a1[0]}")
    print(f"  Algorithm 2 (no invariant from e₀):     {a2[0]}")
    print(f"  Minimal-poly Poseidon criterion:        {mp}  (False expected on KoalaBear)")
    print("  (Algorithm 3 / full verify_mds_matrix omitted here — slow; see poseidon-tools tests)")


def main() -> None:
    p = KOALABEAR_P
    cauchy = generate_mds_matrix(16, p)
    ref = _reference_test_module()
    circulant = generate_circulant_mds_matrix(ref._KB_MDS_FIRST_ROW_16, p)

    print("MDS security snapshot for width-16 KoalaBear matrices")
    _report("Cauchy (default Grain instance)", cauchy)
    _report("Plonky3 circulant", circulant)


if __name__ == "__main__":
    main()
