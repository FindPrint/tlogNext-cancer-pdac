#!/bin/bash
# Lanceur reprenable §8.120 — nuls stratifiés locaux : porte s12401-12410 + ancre s12591-12600.
# Protocole gelé PROTOCOL_8120_gse205154_stratifie.md (SHA a97fe3e3...).
# Réel : run §8.117 existant, non relancé.
set -u
BASE=/home/hatch/workspace/runs/pdac-v6
PIPE=/home/hatch/workspace/runs/biophysique-hp35/universal_v6.2.0_cohen.py
BUILDER=$BASE/nulls_lot_next/scripts/build_null_895_stratifie.py
REAL=$BASE/pdac_8117_gse205154_fluxes.csv
STRATES=$BASE/strates_8120_gse205154.csv
cd "$BASE" || exit 1
run_one() {
  local label=$1 csv=$2 out=$3
  if [ -f "$BASE/$out/master_results.json" ]; then echo "SKIP $label"; return 0; fi
  echo "START $label $(date -u +%FT%TZ)"
  python3 "$PIPE" --input "$csv" --mode fast --output "$BASE/$out" > "$BASE/logs_8120__$label.log" 2>&1
  local rc=$?
  echo "DONE $label rc=$rc $(date -u +%FT%TZ)"
  return $rc
}
# nuls stratifiés porte + ancre : construction (idempotente)
for s in 12401 12402 12403 12404 12405 12406 12407 12408 12409 12410 12591 12592 12593 12594 12595 12596 12597 12598 12599 12600; do
  if [ ! -f "$BASE/pdac_8120_gse205154_fluxes_strat_nul_s$s.csv" ]; then
    python3 "$BUILDER" --real "$REAL" --seed "$s" --control step --strata "$STRATES" --out "$BASE/pdac_8120_gse205154_fluxes_strat_nul_s$s.csv" || exit 1
  fi
done
export BASE PIPE REAL
export -f run_one
# porte + ancre : 20 runs, 2 workers
{
  for s in 12401 12402 12403 12404 12405 12406 12407 12408 12409 12410 12591 12592 12593 12594 12595 12596 12597 12598 12599 12600; do
    echo "nul_s$s $BASE/pdac_8120_gse205154_fluxes_strat_nul_s$s.csv results_fast_v62_8120_gse205154_strat_nul_s$s"
  done
} | xargs -P 2 -L 1 bash -c 'run_one "$@"' _
echo "LOT LOCAL 8120 TERMINE $(date -u +%FT%TZ)"
