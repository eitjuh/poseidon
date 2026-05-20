"""
Experiment 6 — CICO problem (relaxed verifier demo).

Full searches are CPU-heavy; this script documents the API and points to the
official sample solver in poseidon-tools. For a real attempt:

  python -m bounties.cico_sample_challenger --m 5 --max-attempts 1000000
"""

from __future__ import annotations

import random

from bounties.cico_verifier import verify_cico_solution_relaxed
from lib.params import KOALABEAR_P


def main() -> None:
    p = KOALABEAR_P
    rng = random.Random(2026)
    free = [rng.randrange(p) for _ in range(14)]

    print("CICO (Constrained Input Constrained Output), KoalaBear, R_F=6, R_P=8")
    print("  Fixed inputs: C1=0xc09de4, C2=0xee6282")
    print("  Goal: P⁺(C1,C2,free…)[:2] = (0,0)  [permutation_plus_linear]")
    print()

    for m in (0, 4, 8):
        ok = verify_cico_solution_relaxed(
            free, m=m, prime=p, alpha=3, k=2, t=16, r_f=6, r_p=8
        )
        print(f"  verify_cico_solution_relaxed(random free, m={m}): {ok}")

    print()
    print("To run a bounded search locally (slow):")
    print("  cd vendor/poseidon-tools")
    print("  python -m bounties.cico_sample_challenger --m 5 --max-attempts 50000")


if __name__ == "__main__":
    main()
