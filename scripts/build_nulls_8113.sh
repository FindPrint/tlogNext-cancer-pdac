#!/bin/bash
# Construction des 400 nuls stratifiés §8.113 (protocole gelé
# PROTOCOL_8113_gse313117_variantes.md, décision Zackary « Les deux variantes »).
# Variante A : builder gelé build_null_895_stratifie.py (SHA d93eb2f6...),
#   strates PurIST_tempus 57/22, graines 11201-11400.
# Variante B : copie documentée build_null_8113_min7.py (SHA 681b6583...,
#   MIN_STRATUM 7), strates PurIST_rnaseq 72/7, graines 11401-11600.
# Réel : pdac_8102_gse313117_fluxes.csv (SHA 6b83243f...), contrôle step.
# Reprenable : saute les CSV déjà présents. Sortie : 400 CSV dans lot_8113/
# + nulls_8113_sha256.json.
set -u
PDAC=/home/hatch/workspace/runs/pdac-v6
REAL="$PDAC/pdac_8102_gse313117_fluxes.csv"
mkdir -p "$PDAC/lot_8113"
cd "$PDAC" || exit 1
for s in $(seq 11201 11400); do
  out="$PDAC/lot_8113/pdac_8113_gse313117_fluxes_nulA_s${s}.csv"
  [ -f "$out" ] || python3 "$PDAC/nulls_lot_next/scripts/build_null_895_stratifie.py" \
    --real "$REAL" --seed "$s" --control step \
    --strata "$PDAC/strates_8113_gse313117_purist_tempus.csv" --out "$out" \
    || { echo "ECHEC variante A graine $s" >&2; exit 1; }
done
for s in $(seq 11401 11600); do
  out="$PDAC/lot_8113/pdac_8113_gse313117_fluxes_nulB_s${s}.csv"
  [ -f "$out" ] || python3 "$PDAC/build_null_8113_min7.py" \
    --real "$REAL" --seed "$s" --control step \
    --strata "$PDAC/strates_8113_gse313117_purist_rnaseq.csv" --out "$out" \
    || { echo "ECHEC variante B graine $s" >&2; exit 1; }
done
python3 - "$PDAC" <<'EOF'
import hashlib, json, sys
pdac = sys.argv[1]
def h(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
out = {"protocole": "PROTOCOL_8113_gse313117_variantes.md",
       "real": "pdac_8102_gse313117_fluxes.csv",
       "real_sha256": "6b83243f7ddf26ec2b206373b4f0afaa3808572e336079b4f0ceb0ea999224b7",
       "control": "step",
       "variante_A": {"builder": "nulls_lot_next/scripts/build_null_895_stratifie.py",
                      "builder_sha256": "d93eb2f69fe2bcdc492873ad20b8ae5864e66143c8c16e0f45b2155491e6aaf2",
                      "strates": "strates_8113_gse313117_purist_tempus.csv",
                      "strates_sha256": h(f"{pdac}/strates_8113_gse313117_purist_tempus.csv"),
                      "seeds": list(range(11201, 11401)), "nulls": {}},
       "variante_B": {"builder": "build_null_8113_min7.py",
                      "builder_sha256": h(f"{pdac}/build_null_8113_min7.py"),
                      "strates": "strates_8113_gse313117_purist_rnaseq.csv",
                      "strates_sha256": h(f"{pdac}/strates_8113_gse313117_purist_rnaseq.csv"),
                      "seeds": list(range(11401, 11601)), "nulls": {}}}
for s in range(11201, 11401):
    f = f"pdac_8113_gse313117_fluxes_nulA_s{s}.csv"
    out["variante_A"]["nulls"][f] = h(f"{pdac}/lot_8113/{f}")
for s in range(11401, 11601):
    f = f"pdac_8113_gse313117_fluxes_nulB_s{s}.csv"
    out["variante_B"]["nulls"][f] = h(f"{pdac}/lot_8113/{f}")
json.dump(out, open(f"{pdac}/nulls_8113_sha256.json", "w"), indent=2)
print("nulls_8113_sha256.json écrit : 200 + 200 nuls")
EOF
