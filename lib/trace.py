"""
Round-by-round tracing of the Poseidon1 permutation.

Useful when exploring algebraic structure, reduced-round attacks, or
comparing full vs partial round diffusion.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterator

from poseidon.poseidon import Poseidon


@dataclass
class RoundStep:
    phase: str  # "full" | "partial" | "initial_linear"
    index: int
    state_in: list[int]
    state_out: list[int]


class TracedPoseidon(Poseidon):
    """Poseidon with an iterator that records every round transition."""

    def trace_permutation(
        self,
        state: list[int],
        *,
        plus_linear: bool = False,
    ) -> tuple[list[int], list[RoundStep]]:
        if len(state) != self.t:
            raise ValueError(f"State must have {self.t} elements, got {len(state)}")

        steps: list[RoundStep] = []
        state = list(state)
        if plus_linear:
            from poseidon.mds_matrix import apply_mds

            before = list(state)
            state = apply_mds(state, self.mds, self.prime)
            steps.append(
                RoundStep("initial_linear", -1, before, list(state))
            )

        half_f = self.r_f // 2
        rc_idx = 0

        for i in range(half_f):
            before = list(state)
            state = self._full_round(state, self.round_constants[rc_idx])
            steps.append(RoundStep("full", i, before, list(state)))
            rc_idx += 1

        for i in range(self.r_p):
            before = list(state)
            state = self._partial_round(state, self.round_constants[rc_idx])
            steps.append(RoundStep("partial", i, before, list(state)))
            rc_idx += 1

        for i in range(half_f):
            before = list(state)
            state = self._full_round(state, self.round_constants[rc_idx])
            steps.append(RoundStep("full", half_f + i, before, list(state)))
            rc_idx += 1

        return state, steps


def hamming_weight_mod_p(state: list[int], prime: int) -> int:
    """Count non-zero state words (rough diffusion proxy)."""
    return sum(1 for x in state if x % prime != 0)
