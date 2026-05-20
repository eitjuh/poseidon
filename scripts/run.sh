#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
VENDOR="$ROOT/vendor/poseidon-tools"

if [[ ! -d "$VENDOR/poseidon" ]]; then
  echo "Run: pnpm setup   (or: bash scripts/setup.sh)"
  exit 1
fi

if [[ -d "$ROOT/.venv" ]]; then
  # shellcheck disable=SC1091
  source "$ROOT/.venv/bin/activate"
fi

export PYTHONPATH="$ROOT:$VENDOR:${PYTHONPATH:-}"
exec "$@"
