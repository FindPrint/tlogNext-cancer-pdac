#!/bin/bash
# Lot local §8.125 : 12 réels + ancre locale 5 graines x 12 rotations = 72 runs.
# Reprenable : saute tout run dont master_results.json existe. Chemins absolus.
set -u
BASE=/home/hatch/workspace/runs/pdac-v6
PIPE=/home/hatch/workspace/runs/biophysique-hp35/universal_v6.2.0_cohen.py
BUILDER=$BASE/nulls_lot_next/scripts/build_null_894.py
LOG=$BASE/lot_8125.log
cd "$BASE" || exit 1
echo "=== LOT 8125 LOCAL $(date -u +%FT%TZ) ===" >> "$LOG"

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

python3 - <<'PYEOF' > /tmp/lot8125_jobs.txt
import json
d = json.load(open('/home/hatch/workspace/runs/pdac-v6/rotations_8125_sha.json'))
for k, v in sorted(d['rotations'].items(), key=lambda kv: int(kv[0][1:])):
    r = int(k[1:]); f = v['csv']
    tag = f"8125_r{r}_{v['paire']}_rot_{v['controle'].lower()}"
    print(f"{f}\tresults_fast_v62_{tag}")
    for s in range(23001 + r * 200, 23006 + r * 200):
        print(f"NUL\t{f}\t{s}\t{v['controle']}\t{tag}")
PYEOF

grep -v '^NUL' /tmp/lot8125_jobs.txt > /tmp/lot8125_reels.txt
grep '^NUL' /tmp/lot8125_jobs.txt > /tmp/lot8125_nuls.txt

xargs -a /tmp/lot8125_reels.txt -P 2 -L 1 bash -c 'run_one "$1" "$2"' _

while IFS=$'\t' read -r _ csv seed ctrl tag; do
  nul_csv="${csv%.csv}_nul_s${seed}.csv"
  if [ ! -f "$nul_csv" ]; then
    python3 "$BUILDER" --real "$csv" --seed "$seed" --control "$ctrl" --out "$nul_csv" >> "$LOG" 2>&1 || { echo "ECHEC BUILDER $nul_csv" >> "$LOG"; continue; }
  fi
  echo "$nul_csv	results_fast_v62_${tag}_nul_s${seed}"
done < /tmp/lot8125_nuls.txt > /tmp/lot8125_nuls_run.txt

xargs -a /tmp/lot8125_nuls_run.txt -P 2 -L 1 bash -c 'run_one "$1" "$2"' _

echo "=== LOT 8125 LOCAL TERMINE $(date -u +%FT%TZ) ===" >> "$LOG"
