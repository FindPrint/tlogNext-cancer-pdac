#!/bin/bash
# §8.125 addendum r1 : production LOCALE des 15 nuls manquants du bloc b7
# (rotation r1, GSE62452, contrôle CLDN18, graines 23311-23325).
# Reprenable : saute tout run dont master_results.json existe. Chemins absolus.
set -u
BASE=/home/hatch/workspace/runs/pdac-v6
PIPE=/home/hatch/workspace/runs/biophysique-hp35/universal_v6.2.0_cohen.py
BUILDER=$BASE/nulls_lot_next/scripts/build_null_894.py
LOG=$BASE/lot_8125_r1b7.log
CSV=pdac_8125_gse62452_rot_cldn18.csv
TAG=8125_r1_gse62452_rot_cldn18
cd "$BASE" || exit 1
echo "=== LOT 8125 R1B7 LOCAL $(date -u +%FT%TZ) ===" >> "$LOG"

run_one() {
  local csv="$1" out="$2"
  if [ -f "$out/master_results.json" ]; then echo "SKIP $out" >> "$LOG"; return 0; fi
  python3 "$PIPE" --input "$csv" --mode fast --output "$out" >> "$LOG" 2>&1
  local rc=$?
  if [ $rc -ne 0 ]; then echo "ECHEC rc=$rc $out" >> "$LOG"; return 1; fi
  echo "OK $out" >> "$LOG"
}
export -f run_one
export BASE PIPE BUILDER LOG

: > /tmp/lot8125_r1b7_run.txt
for seed in $(seq 23311 23325); do
  nul_csv="${CSV%.csv}_nul_s${seed}.csv"
  if [ ! -f "$nul_csv" ]; then
    python3 "$BUILDER" --real "$CSV" --seed "$seed" --control CLDN18 --out "$nul_csv" >> "$LOG" 2>&1 || { echo "ECHEC BUILDER $nul_csv" >> "$LOG"; continue; }
  fi
  echo "$nul_csv	results_fast_v62_${TAG}_nul_s${seed}" >> /tmp/lot8125_r1b7_run.txt
done

xargs -a /tmp/lot8125_r1b7_run.txt -P 2 -L 1 bash -c 'run_one "$1" "$2"' _

echo "=== LOT 8125 R1B7 LOCAL TERMINE $(date -u +%FT%TZ) ===" >> "$LOG"
