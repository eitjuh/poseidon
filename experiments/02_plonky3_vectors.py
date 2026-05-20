"""
Experiment 2 — Reproduce Plonky3 KoalaBear permutation test vectors.

Cross-checking against production ZK stacks (Plonky3) signals implementation literacy.
"""

from __future__ import annotations

from lib.plonky3_vectors import expected_perm_0_to_15, make_plonky3_poseidon16


def main() -> None:
    pos = make_plonky3_poseidon16()
    expected = expected_perm_0_to_15()
    inp = list(range(16))
    out = pos.permutation(inp)

    match = out == expected
    print(f"Plonky3 KoalaBear Perm([0..15]): {'PASS' if match else 'FAIL'}")
    if not match:
        for i, (a, b) in enumerate(zip(out, expected)):
            if a != b:
                print(f"  word {i}: got {a}, expected {b}")
        raise SystemExit(1)

    # Compression-mode hash shape used in bounty challenges
    h = pos.compression_mode_hash([0] * 16, out_length=16)
    print(f"compression_mode_hash(0×16)[:4] = {h[:4]} …")


if __name__ == "__main__":
    main()
