#!/bin/bash
# Lot local §8.124 : 3 réels + ancre locale 12 graines x 3 rotations = 39 runs.
# Nuls stratifiés (builder 895, --control CLDN18, strates permutées).
# Reprenable : saute tout run dont master_results.json existe. Chemins absolus.
set -u
BASE=/home/hatch/workspace/runs/pdac-v6
PIPE=/home/hatch/workspace/runs/biophysique-hp35/universal_v6.2.0_cohen.py
BUILDER=$BASE/nulls_lot_next/scripts/build_null_895_stratifie.py
LOG=$BASE/lot_8124.log
cd "$BASE" || exit 1
echo "=== LOT 8124 LOCAL $(date -u +%FT%TZ) ===" >> "$LOG"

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

python3 - <<'PYEOF' > /tmp/lot8124_jobs.txt
import json
d = json.load(open('/home/hatch/workspace/runs/pdac-v6/rotations_8124_sha.json'))
for paire, v in sorted(d['rotations'].items(), key=lambda kv: kv[1]['r']):
    r = v['r']; f = v['csv']; st = v['strates']
    tag = f"8124_r{r}_{paire}_rot_cldn18"
    print(f"{f}\tresults_fast_v62_{tag}")
    for s in range(22001 + r * 200, 22013 + r * 200):
        print(f"NUL\t{f}\t{s}\t{st}\t{tag}")
PYEOF

grep -v '^NUL' /tmp/lot8124_jobs.txt > /tmp/lot8124_reels.txt
grep '^NUL' /tmp/lot8124_jobs.txt > /tmp/lot8124_nuls.txt

xargs -a /tmp/lot8124_reels.txt -P 2 -L 1 bash -c 'run_one "$1" "$2"' _

while IFS=$'\t' read -r _ csv seed strates tag; do
  nul_csv="${csv%.csv}_nul_s${seed}.csv"
  if [ ! -f "$nul_csv" ]; then
    python3 "$BUILDER" --real "$csv" --seed "$seed" --control CLDN18 --strata "$strates" --out "$nul_csv" >> "$LOG" 2>&1 || { echo "ECHEC BUILDER $nul_csv" >> "$LOG"; continue; }
  fi
  echo "$nul_csv	results_fast_v62_${tag}_nul_s${seed}"
done < /tmp/lot8124_nuls.txt > /tmp/lot8124_nuls_run.txt

xargs -a /tmp/lot8124_nuls_run.txt -P 2 -L 1 bash -c 'run_one "$1" "$2"' _

echo "=== LOT 8124 LOCAL TERMINE $(date -u +%FT%TZ) ===" >> "$LOG"
