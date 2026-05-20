"""Smoke tests — fast checks that experiments stay wired correctly."""

from lib.plonky3_vectors import expected_perm_0_to_15, make_plonky3_poseidon16
from lib.params import KOALABEAR_P


def test_koalabear_prime():
    assert KOALABEAR_P == 2**31 - 2**24 + 1


def test_plonky3_permutation_vector():
    pos = make_plonky3_poseidon16()
    assert pos.permutation(list(range(16))) == expected_perm_0_to_15()
