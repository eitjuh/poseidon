"""
Experiment 1 — KoalaBear field and the Poseidon S-box (x ↦ x³).

Shows familiarity with the prime-field arithmetic underlying Poseidon-31.
"""

from __future__ import annotations

import math

from lib.params import KOALABEAR_P


def _is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    r = int(math.isqrt(n))
    d = 3
    while d <= r:
        if n % d == 0:
            return False
        d += 2
    return True


def main() -> None:
    p = KOALABEAR_P
    assert p == 2**31 - 2**24 + 1 == 2_130_706_433

    print(f"KoalaBear prime p = {p}")
    print(f"  bit length: {p.bit_length()}")
    print(f"  is prime (trial division): {_is_prime(p)}")

    # S-box x^3 is a permutation on F_p iff gcd(3, p-1) = 1
    g = math.gcd(3, p - 1)
    print(f"  gcd(3, p-1) = {g}  →  x³ is {'bijective' if g == 1 else 'NOT bijective'} on F_p")

    # Factor p-1 (relevant for MDS / root-of-unity arguments in bounty spec)
    pm1 = p - 1
    print(f"  p-1 = 2^{pm1.bit_length() - 1} × …  (2-adicity: {(pm1 & -pm1).bit_length() - 1})")

    # Multiplicative order of 3 divides p-1; orbit length of x ↦ x³ is a divisor of (p-1)/gcd(3,p-1)
    order_3 = (p - 1) // g
    print(f"  max S-box cycle length on F_p^×: divides {order_3:,}")


if __name__ == "__main__":
    main()
