#!/bin/bash
# Ancre locale §8.113 — bloc 19 : variante A graines 11391-11400,
# variante B graines 11591-11600 (protocole gelé PROTOCOL_8113).
# Reprenable : saute tout run dont master_results.json existe déjà,
# n'écrase jamais un dossier de run terminé. 2 workers (xargs -P2).
# Chemins absolus ($HOME vide sous systemd-run).
set -u
PDAC=/home/hatch/workspace/runs/pdac-v6
PIPE=/home/hatch/workspace/runs/biophysique-hp35/universal_v6.2.0_cohen.py
LOG="$PDAC/lot_8113/anchor_8113.log"
mkdir -p "$PDAC/lot_8113"
run_one() {
  local variant="$1" seed="$2"
  local out="$PDAC/lot_8113/results_fast_8113_gse313117_nul${variant}_s${seed}"
  if [ -f "$out/master_results.json" ]; then
    echo "$(date -u +%FT%TZ) SKIP ${variant} s${seed} (déjà fait)" >> "$LOG"
    return 0
  fi
  echo "$(date -u +%FT%TZ) START ${variant} s${seed}" >> "$LOG"
  python3 "$PIPE" --input "$PDAC/lot_8113/pdac_8113_gse313117_fluxes_nul${variant}_s${seed}.csv" \
    --mode fast --output "$out" >> "$LOG" 2>&1
  local rc=$?
  echo "$(date -u +%FT%TZ) END ${variant} s${seed} rc=$rc" >> "$LOG"
  return $rc
}
export PDAC PIPE LOG
export -f run_one
{
  for s in $(seq 11391 11400); do echo "A $s"; done
  for s in $(seq 11591 11600); do echo "B $s"; done
} | xargs -P2 -n2 bash -c 'run_one "$@"' _
echo "$(date -u +%FT%TZ) ANCRE TERMINÉE" >> "$LOG"
ls "$PDAC"/lot_8113/results_fast_8113_gse313117_nul*_s*/master_results.json | wc -l >> "$LOG"
