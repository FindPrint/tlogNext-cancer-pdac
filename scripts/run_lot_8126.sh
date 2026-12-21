#!/bin/bash
# Lot local §8.126 : réel + porte 26001-26010 + ancres jugement 26201-26210 = 21 runs.
# Nuls ordinaires (builder 894, --control step). Reprenable : saute tout run
# dont master_results.json existe. Chemins absolus (protocole gelé 7aefe095).
# Version parallélisée (-P 2) le 19 déc. 14h16 EST : mêmes graines, mêmes
# dossiers, mêmes règles de reprise ; seul l'ordonnancement change (le lot
# séquentiel d'origine est le chemin critique du premier verdict).
set -u
BASE=/home/hatch/workspace/runs/pdac-v6
PIPE=/home/hatch/workspace/runs/biophysique-hp35/universal_v6.2.0_cohen.py
BUILDER=$BASE/nulls_lot_next/scripts/build_null_894.py
LOG=$BASE/lot_8126.log
CSV=pdac_8126_cptac_fluxes.csv
TAG=8126_cptac
cd "$BASE" || exit 1
echo "=== LOT 8126 LOCAL (parallèle -P 2) $(date -u +%FT%TZ) ===" >> "$LOG"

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

# Construire les nuls manquants (séquentiel, rapide), puis lancer en parallèle.
JOBS=$(mktemp /tmp/lot8126_jobs.XXXXXX)
echo "$CSV results_fast_v62_${TAG}" >> "$JOBS"
for s in 26001 26002 26003 26004 26005 26006 26007 26008 26009 26010 26201 26202 26203 26204 26205 26206 26207 26208 26209 26210; do
  nul="pdac_8126_cptac_fluxes_nul_s${s}.csv"
  if [ ! -f "$nul" ]; then
    python3 "$BUILDER" --real "$CSV" --seed "$s" --control step --out "$nul" >> "$LOG" 2>&1
    rc=$?
    if [ $rc -ne 0 ]; then echo "ECHEC builder rc=$rc s$s" >> "$LOG"; exit 1; fi
  fi
  echo "$nul results_fast_v62_${TAG}_nul_s${s}" >> "$JOBS"
done

xargs -a "$JOBS" -P 2 -L 1 bash -c 'run_one "$1" "$2"' _
rm -f "$JOBS"

echo "=== LOT 8126 LOCAL TERMINE $(date -u +%FT%TZ) ===" >> "$LOG"
