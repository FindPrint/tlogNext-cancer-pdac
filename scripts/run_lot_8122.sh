#!/bin/bash
# Lot local §8.122 : 24 réels + ancre locale 5 graines × 24 rotations = 144 runs.
# Reprenable : saute tout run dont master_results.json existe. Chemins absolus.
set -u
BASE=/home/hatch/workspace/runs/pdac-v6
PIPE=/home/hatch/workspace/runs/biophysique-hp35/universal_v6.2.0_cohen.py
BUILDER=$BASE/nulls_lot_next/scripts/build_null_894.py
LOG=$BASE/lot_8122.log
cd "$BASE" || exit 1
echo "=== LOT 8122 LOCAL $(date -u +%FT%TZ) ===" >> "$LOG"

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

python3 - <<'PYEOF' > /tmp/lot8122_jobs.txt
import json
rots = json.load(open('/home/hatch/workspace/runs/pdac-v6/rotations_8122_sha.json'))
for k, v in sorted(rots.items(), key=lambda kv: kv[1]['rotation']):
    f = v['fichier']; tag = f"8122_{v['paire']}_rot_{v['controle'].lower()}"
    print(f"{f}\tresults_fast_v62_{tag}")
    for s in range(v['graines_locales'][0], v['graines_locales'][1] + 1):
        print(f"NUL\t{f}\t{s}\t{v['controle']}\t{tag}")
PYEOF

# Réels d'abord, puis nuls d'ancre (construction + run), 2 travailleurs.
grep -v '^NUL' /tmp/lot8122_jobs.txt | while IFS=$'\t' read -r csv out; do echo "$csv $out"; done > /tmp/lot8122_reels.txt
grep '^NUL' /tmp/lot8122_jobs.txt > /tmp/lot8122_nuls.txt

xargs -a /tmp/lot8122_reels.txt -P 2 -L 1 bash -c 'run_one "$1" "$2"' _

while IFS=$'\t' read -r _ csv seed ctrl tag; do
  nul_csv="${csv%.csv}_nul_s${seed}.csv"
  if [ ! -f "$nul_csv" ]; then
    python3 "$BUILDER" --real "$csv" --seed "$seed" --control "$ctrl" --out "$nul_csv" >> "$LOG" 2>&1 || { echo "ECHEC BUILD $nul_csv" >> "$LOG"; continue; }
  fi
  echo "$nul_csv results_fast_v62_${tag}_nul_s${seed}"
done < /tmp/lot8122_nuls.txt > /tmp/lot8122_nuljobs.txt

xargs -a /tmp/lot8122_nuljobs.txt -P 2 -L 1 bash -c 'run_one "$1" "$2"' _

DONE=$(find . -maxdepth 2 -path "*8122*" -name master_results.json | wc -l)
echo "=== FIN LOT 8122 LOCAL $(date -u +%FT%TZ) master_results=$DONE/144 ===" >> "$LOG"
