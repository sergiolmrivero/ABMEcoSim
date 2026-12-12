#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
PYTHON="${PYTHON:-/home/rivero/.local/bin/.venv/bin/python}"
"$PYTHON" -m pip install -e "$ROOT"