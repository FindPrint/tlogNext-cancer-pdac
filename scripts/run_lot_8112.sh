#!/bin/bash
# Lot §8.112 : 11 nuls v6.2 fast, reprenable (saute si
# master_results.json existe), jamais d'écrasement.
# Protocole gelé PROTOCOL_8112_validation_therapeutique.md §3.
set -u
cd /home/hatch/workspace/runs/pdac-v6 || exit 1
PIPE=/home/hatch/workspace/runs/biophysique-hp35/universal_v6.2.0_cohen.py
for g in 9811 9812 9813 9814 9815 9816 9817 9818 9819 9820 42; do
  out=/home/hatch/workspace/runs/pdac-v6/results_fast_v62_8112_prince_nul_s${g}
  csv=/home/hatch/workspace/runs/pdac-v6/pdac_8112_prince_fluxes_nul_s${g}.csv
  if [ -f "$out/master_results.json" ]; then
    echo "SKIP s${g} deja fait $(date -u +%H:%M:%S)"
    continue
  fi
  echo "RUN s${g} debut $(date -u +%H:%M:%S)"
  python3 "$PIPE" --input "$csv" --mode fast --output "$out" \
    > "/home/hatch/workspace/runs/pdac-v6/logs_8112_nul_s${g}.txt" 2>&1
  echo "RUN s${g} exit=$? fin $(date -u +%H:%M:%S)"
done
echo "LOT_8112_DONE"
