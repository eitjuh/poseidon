"""
Parameters aligned with the Ethereum Foundation Poseidon Initiative (2026).

References:
  - https://www.poseidon-initiative.info/
  - https://esp.ethereum.foundation/applicants/rfp/poseidon_stg_2026
  - khovratovich/poseidon-tools (bounties/docs/bounty2026.tex)
"""

from __future__ import annotations

from dataclasses import dataclass

# KoalaBear: 2^31 - 2^24 + 1 (Stark / Plonky3 ecosystem)
KOALABEAR_P: int = (1 << 31) - (1 << 24) + 1  # 2130706433

# CICO bounty fixed words (bounty2026 §3.4)
CICO_C1: int = 0xC09DE4
CICO_C2: int = 0xEE6282

# 16th root of unity used in the density challenge (initiative page)
DENSITY_W: int = 148_625_052


@dataclass(frozen=True)
class PoseidonInstance:
    """A named Poseidon1 instance over KoalaBear."""

    name: str
    prime: int = KOALABEAR_P
    alpha: int = 3
    t: int = 16
    r_f: int = 8
    r_p: int = 20

    def __str__(self) -> str:
        return f"{self.name} (t={self.t}, R_F={self.r_f}, R_P={self.r_p}, α={self.alpha})"


# Instances referenced in EF materials
POSEIDON31_BOUNTY = PoseidonInstance("Poseidon-31 (collision prize)", r_f=8, r_p=20)
POSEIDON31_CICO = PoseidonInstance("Poseidon-31 CICO", r_f=6, r_p=8)
POSEIDON31_DENSITY = PoseidonInstance("Poseidon-31 density", r_f=6, r_p=6)
POSEIDON31_REDUCED = PoseidonInstance("Poseidon-31 reduced (trace)", r_f=6, r_p=2)

# Plonky3 / leanSpec width-16 (RF=8, RP=20, circulant MDS)
PLONKY3_KB_16 = PoseidonInstance("Plonky3 KoalaBear w=16", r_f=8, r_p=20)
