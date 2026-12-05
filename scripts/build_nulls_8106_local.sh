#!/bin/bash
# §8.106 — Construction des 60 nuls stratifiés de l'ancre locale (bloc 19,
# 10 par paire x 6 paires). Protocole gelé PROTOCOL_8106_nulls_stratifies.md
# (SHA 04c5694b8acb4a439a9103f093c78842dea8965b76c8c4c6d9d50df99d076d89).
# Builder : nulls_lot_next/scripts/build_null_895_stratifie.py
# (SHA d93eb2f69fe2bcdc492873ad20b8ae5864e66143c8c16e0f45b2155491e6aaf2).
# Graines bloc 19 (FIRST = pair_start + 19*10) :
#   tcga_v4 10191-10200 ; immune_tcga 10391-10400 ; parp_tcga 10591-10600 ;
#   geo57495 10791-10800 ; icgc 10991-11000 ; hp35 11191-11200.
# Sorties : nulls_8106_local/pdac_8106_<paire>_fluxes_nulstrat_s<graine>.csv
# + manifeste SHA nulls_8106_local/nulls_8106_local_sha256.json.
# Reprenable : un CSV déjà présent n'est jamais reconstruit ni écrasé.
set -u
PDAC=/home/hatch/workspace/runs/pdac-v6
BUILDER="$PDAC/nulls_lot_next/scripts/build_null_895_stratifie.py"
OUTDIR="$PDAC/nulls_8106_local"
mkdir -p "$OUTDIR"
cd "$PDAC" || exit 1

declare -A REAL=(
  [tcga_v4]="pdac_tcga_fluxes_v4.csv"
  [immune_tcga]="pdac_immune_tcga_fluxes.csv"
  [parp_tcga]="pdac_tcga_fluxes_parp.csv"
  [geo57495]="pdac_879_geo57495_fluxes.csv"
  [icgc]="pdac_icgc_fluxes.csv"
  [hp35]="/home/hatch/workspace/runs/biophysique-hp35/test_biophysique_input.csv"
)
declare -A START=(
  [tcga_v4]=10001 [immune_tcga]=10201 [parp_tcga]=10401
  [geo57495]=10601 [icgc]=10801 [hp35]=11001
)

fails=0
for pair in tcga_v4 immune_tcga parp_tcga geo57495 icgc hp35; do
  first=$(( START[$pair] + 190 ))
  for i in $(seq 0 9); do
    seed=$(( first + i ))
    out="$OUTDIR/pdac_8106_${pair}_fluxes_nulstrat_s${seed}.csv"
    if [ -f "$out" ]; then
      echo "SAUTE (existe) $out"
      continue
    fi
    python3 "$BUILDER" --real "${REAL[$pair]}" --seed "$seed" --control step \
      --strata "strates_8106/strates_8106_${pair}.csv" --out "$out"
    ec=$?
    echo "BUILD $pair s$seed exit=$ec -> $out"
    [ "$ec" -ne 0 ] && fails=$((fails + 1))
  done
done

# Manifeste SHA des 60 CSV nuls (provenance).
python3 - <<'PYEOF'
import hashlib, json, os
d = "/home/hatch/workspace/runs/pdac-v6/nulls_8106_local"
manifest = {}
for name in sorted(os.listdir(d)):
    if name.endswith(".csv"):
        p = os.path.join(d, name)
        manifest[name] = hashlib.sha256(open(p, "rb").read()).hexdigest()
with open(os.path.join(d, "nulls_8106_local_sha256.json"), "w") as f:
    json.dump(manifest, f, indent=2, sort_keys=True)
print(f"Manifeste : {len(manifest)} CSV nuls hachés")
PYEOF

echo "BUILD_NULLS_8106_LOCAL_DONE fails=$fails"
[ "$fails" -eq 0 ]
