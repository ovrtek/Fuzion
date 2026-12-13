#!/usr/bin/env bash
# Fuzion Engine - baseline launcher (export stage; optional Krom compile + run).
#
# Runs fuzion_baseline.py for every phase against either a Blender/Goo Engine
# binary or a Python interpreter that has the `bpy` module installed.
# Blender's user config, scripts and extensions are redirected into the output
# directory so the user's real Blender/Goo Engine profile is never touched.
#
#   tools/baseline/run_baseline.sh --blender "/path/to/goo-engine/blender" \
#       --sdk /path/to/ArmorySDK-2026-2-COPY --out ./baseline-results
#
#   tools/baseline/run_baseline.sh --python /path/to/venv/bin/python \
#       --sdk /path/to/ArmorySDK-copy --out ./baseline-results
#
# Optional: --phases "gameplay_forward npr_twirl"  --target krom|html5
#           --compile (khamake build)  --run (also start Krom with the probe)
#           --headless (also run the build under Node.js with a stand-in Krom)
#           --run-timeout SECONDS  --skip-world-probes
# For stock-versus-Fuzion regression testing use tools/tests/run_tests.py.
set -euo pipefail

BLENDER="" PY="" SDK="" OUT="" EXTRA=()
PHASES="gameplay_forward gameplay_deferred gameplay_binary materials npr_twirl"
while [[ $# -gt 0 ]]; do
  case "$1" in
    --blender) BLENDER="$2"; shift 2 ;;
    --python)  PY="$2"; shift 2 ;;
    --sdk)     SDK="$2"; shift 2 ;;
    --out)     OUT="$2"; shift 2 ;;
    --phases)  PHASES="$2"; shift 2 ;;
    --skip-world-probes) EXTRA+=(--skip-world-probes); shift ;;
    --compile) EXTRA+=(--compile); shift ;;
    --run)     EXTRA+=(--run); shift ;;
    --headless) EXTRA+=(--headless); shift ;;
    --stand-in-tools) EXTRA+=(--stand-in-tools); shift ;;
    --kha|--haxe|--node) EXTRA+=("$1" "$2"); shift 2 ;;
    --target)  EXTRA+=(--target "$2"); shift 2 ;;
    --run-timeout) EXTRA+=(--run-timeout "$2"); shift 2 ;;
    *) echo "unknown argument: $1" >&2; exit 2 ;;
  esac
done
[[ -n "$SDK" && -n "$OUT" ]] || { echo "need --sdk and --out" >&2; exit 2; }
[[ -n "$BLENDER" || -n "$PY" ]] || { echo "need --blender or --python" >&2; exit 2; }

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SDK="$(cd "$SDK" && pwd)"
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"

for phase in $PHASES; do
  iso="$OUT/_isolated_profile/$phase"
  mkdir -p "$iso/config" "$iso/scripts" "$iso/datafiles" "$iso/extensions"
  export BLENDER_USER_CONFIG="$iso/config" BLENDER_USER_SCRIPTS="$iso/scripts" \
         BLENDER_USER_DATAFILES="$iso/datafiles" BLENDER_USER_EXTENSIONS="$iso/extensions"
  log="$OUT/$phase.log"
  echo "== phase $phase (log: $log)"
  if [[ -n "$BLENDER" ]]; then
    "$BLENDER" -b --factory-startup --python-exit-code 1 \
      --python "$HERE/fuzion_baseline.py" -- --sdk "$SDK" --out "$OUT" --phase "$phase" ${EXTRA[@]+"${EXTRA[@]}"} >"$log" 2>&1 || true
  else
    "$PY" "$HERE/fuzion_baseline.py" --sdk "$SDK" --out "$OUT" --phase "$phase" ${EXTRA[@]+"${EXTRA[@]}"} >"$log" 2>&1 || true
  fi
  grep -E '^\[fuzion-baseline\]' "$log" || tail -20 "$log"
done
"${PY:-python3}" "$HERE/summarize_baseline.py" "$OUT" || true
