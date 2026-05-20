#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
VENDOR="$ROOT/vendor/poseidon-tools"

if [[ ! -d "$VENDOR/poseidon" ]]; then
  echo "Cloning khovratovich/poseidon-tools into vendor/ ..."
  mkdir -p "$ROOT/vendor"
  git clone --depth 1 https://github.com/khovratovich/poseidon-tools "$VENDOR"
fi

if [[ ! -d "$ROOT/.venv" ]]; then
  python3 -m venv "$ROOT/.venv"
fi

# shellcheck disable=SC1091
source "$ROOT/.venv/bin/activate"
pip install -q -U pip
pip install -q -e "$ROOT"[dev] 2>/dev/null || pip install -q pytest

echo "Ready. PYTHONPATH includes $VENDOR"
