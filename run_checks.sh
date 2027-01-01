#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if [[ $# -gt 1 || ( $# -eq 1 && "$1" != "--enumerate-only" ) ]]; then
  echo "Usage: bash run_checks.sh [--enumerate-only]" >&2
  exit 2
fi
if [[ "${PYTHONOPTIMIZE:-0}" != "0" && -n "${PYTHONOPTIMIZE:-}" ]]; then
  echo 'Assertions must be enabled; unset PYTHONOPTIMIZE.' >&2
  exit 1
fi
python="${PYTHON:-python3}"
cxx="${CXX:-c++}"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
mkdir -p results/local
"$python" -u code/independent_audit.py | tee results/local/independent_audit.log
"$python" -u code/pure_product_peak_transfer.py | tee results/local/pure_product_peak_transfer.log
"$cxx" -O3 -std=c++17 code/product_feature_observability.cpp -o "$tmp/observability"
"$tmp/observability" | tee results/local/product_feature_observability.log
"$python" -u code/referee_checks.py | tee results/local/referee_checks.log
"$python" -u code/linear_baseline.py | tee results/local/linear_baseline.log
if [[ "${1:-}" == "--enumerate-only" ]]; then
  echo 'All enumeration and mathematical assertions passed; count comparison not run.'
else
  "$python" code/check_logs.py results/local
  echo 'All verification programs passed and expected counts matched.'
fi
