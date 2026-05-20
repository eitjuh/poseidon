"""
Experiment 4 — Wire up EF 2026 bounty instance parameters.

Runs official verifiers on constructed inputs (not claiming bounties — sanity checks).
"""

from __future__ import annotations

from poseidon.poseidon import Poseidon

from bounties.cico_verifier import verify_cico_solution_relaxed
from bounties.partial_collision_verifier import verify_collision_solution
from lib.params import (
    CICO_C1,
    CICO_C2,
    KOALABEAR_P,
    POSEIDON31_CICO,
    POSEIDON31_DENSITY,
)


def main() -> None:
    p = KOALABEAR_P
    print("Bounty instance parameters (KoalaBear, α=3, t=16):\n")

    configs = [
        ("CICO", POSEIDON31_CICO.r_f, POSEIDON31_CICO.r_p, "permutation_plus_linear"),
        ("Density", POSEIDON31_DENSITY.r_f, POSEIDON31_DENSITY.r_p, "compression_mode_hash"),
        ("Collision prize", 8, 20, "compression_mode_hash"),
    ]
    for name, rf, rp, mode in configs:
        total_rc = (rf + rp) * 16
        print(f"  {name:18} R_F={rf}, R_P={rp}, mode={mode}, RCs={total_rc}")

    # --- Partial collision: identical inputs must fail verifier ---
    x = [1] * 15
    ok_same = verify_collision_solution(
        x, list(x), t=1, prime=p, ell=16, r_f=8, r_p=20, t_perm=16, alpha=3
    )
    print(f"\nPartial collision verifier rejects x==y: {not ok_same} (expect True)")

    # --- CICO: run relaxed verifier on random-ish input (expect fail at m=0) ---
    free = [0] * 14
    ok_cico = verify_cico_solution_relaxed(
        free, m=0, prime=p, alpha=3, k=2, t=16, r_f=6, r_p=8
    )
    print(f"CICO relaxed (m=0) on zero free inputs: {ok_cico}")

    # --- Show CICO state layout ---
    full_state = [CICO_C1, CICO_C2] + free
    pos = Poseidon(p, alpha=3, t=16, r_f=6, r_p=8)
    out = pos.permutation_plus_linear(full_state)
    print(f"CICO P⁺([C1,C2,0×14])[:4] = {out[:4]}  (targets C3,C4 = 0,0)")


if __name__ == "__main__":
    main()
