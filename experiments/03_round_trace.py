"""
Experiment 3 — Round-by-round diffusion trace (reduced partial rounds).

Illustrates the Poseidon1 schedule: R_F/2 full → R_P partial → R_F/2 full,
and how partial rounds only apply S-box to word 0.
"""

from __future__ import annotations

from lib.params import KOALABEAR_P, POSEIDON31_REDUCED
from lib.trace import TracedPoseidon, hamming_weight_mod_p


def main() -> None:
    inst = POSEIDON31_REDUCED
    pos = TracedPoseidon(
        prime=inst.prime,
        alpha=inst.alpha,
        t=inst.t,
        r_f=inst.r_f,
        r_p=inst.r_p,
    )

    state0 = [1] + [0] * (inst.t - 1)
    final, steps = pos.trace_permutation(state0)

    print(f"Instance: {inst}")
    print(f"Input Hamming weight: {hamming_weight_mod_p(state0, KOALABEAR_P)}")
    print(f"{'phase':<16} {'idx':>3}  {'hw_in':>5} → {'hw_out':>5}")
    print("-" * 40)

    for s in steps:
        hw_in = hamming_weight_mod_p(s.state_in, KOALABEAR_P)
        hw_out = hamming_weight_mod_p(s.state_out, KOALABEAR_P)
        print(f"{s.phase:<16} {s.index:>3}  {hw_in:>5} → {hw_out:>5}")

    print(f"\nFinal state[0..3]: {final[:4]}")
    print(
        "Note: partial rounds only S-box index 0; full rounds S-box all t words."
    )


if __name__ == "__main__":
    main()
