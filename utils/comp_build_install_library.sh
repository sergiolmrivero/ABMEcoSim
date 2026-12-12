#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

python3 -m compileall .
python3 -m build
pip install -e "$ROOT"
python3 -c "import ABMEcoSim; print('OK')"
