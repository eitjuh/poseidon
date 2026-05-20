"""Run every experiment script and print a short summary."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

EXPERIMENTS = [
    "01_field_and_sbox",
    "02_plonky3_vectors",
    "03_round_trace",
    "04_bounty_instances",
    "05_mds_security_snapshot",
    "06_cico_relaxed_search",
]


def _run_module(name: str) -> None:
    path = Path(__file__).parent / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load {path}")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    print(f"\n{'=' * 60}\n▶ {name}\n{'=' * 60}")
    spec.loader.exec_module(mod)
    if hasattr(mod, "main"):
        mod.main()


def main() -> None:
    for name in EXPERIMENTS:
        _run_module(name)
    print("\n✓ All experiments finished.")


if __name__ == "__main__":
    main()
