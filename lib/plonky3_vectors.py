"""Test vectors from Plonky3 / leanSpec (KoalaBear, width 16)."""

from __future__ import annotations

import importlib.util
from pathlib import Path

from poseidon.mds_matrix import generate_circulant_mds_matrix
from poseidon.poseidon import Poseidon

from lib.params import KOALABEAR_P, PLONKY3_KB_16

_VENDOR_TESTS = (
    Path(__file__).resolve().parent.parent
    / "vendor"
    / "poseidon-tools"
    / "tests"
    / "test_poseidon.py"
)


def _reference_test_module():
    """Load Plonky3 constants from poseidon-tools (single source of truth)."""
    spec = importlib.util.spec_from_file_location(
        "poseidon_tools_test_poseidon", _VENDOR_TESTS
    )
    if spec is None or spec.loader is None:
        raise RuntimeError(
            f"Run pnpm setup first — missing {_VENDOR_TESTS}"
        )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def make_plonky3_poseidon16() -> Poseidon:
    ref = _reference_test_module()
    mds = generate_circulant_mds_matrix(ref._KB_MDS_FIRST_ROW_16, KOALABEAR_P)
    return Poseidon(
        prime=KOALABEAR_P,
        alpha=PLONKY3_KB_16.alpha,
        t=PLONKY3_KB_16.t,
        r_f=PLONKY3_KB_16.r_f,
        r_p=PLONKY3_KB_16.r_p,
        mds=mds,
        round_constants=ref._KB_ROUND_CONSTANTS_16,
    )


def expected_perm_0_to_15() -> list[int]:
    return list(_reference_test_module()._KB_EXPECTED_16)
