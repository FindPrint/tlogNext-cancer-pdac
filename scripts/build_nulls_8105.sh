#!/bin/bash
# Construction des 10 nuls LOCAUX du lot §8.105 (bloc 18, graines 9701-9710).
# Builder gelé build_null_894.py (SHA 298a7791...) avec --control step,
# à partir du CSV réel pdac_8102_gse313117_fluxes.csv (SHA 6b83243f...).
# Non-régression s9511 vérifiée avant : reconstruit octet à octet identique
# au fichier §8.102 (SHA d254d0c9...).
# Sortie : 10 CSV + nulls_8105_local_sha256.json (SHAs des 10 nuls).
set -u
PDAC=/home/hatch/workspace/runs/pdac-v6
BUILDER="$PDAC/nulls_lot_next/scripts/build_null_894.py"
REAL="$PDAC/pdac_8102_gse313117_fluxes.csv"
cd "$PDAC" || exit 1
for s in $(seq 9701 9710); do
  python3 "$BUILDER" --real "$REAL" --seed "$s" --control step --out "$PDAC/pdac_8102_gse313117_fluxes_nul_s${s}.csv" || { echo "ECHEC graine $s" >&2; exit 1; }
done
python3 - "$PDAC" <<'EOF'
import hashlib, json, sys
pdac = sys.argv[1]
out = {}
for s in range(9701, 9711):
    p = f"{pdac}/pdac_8102_gse313117_fluxes_nul_s{s}.csv"
    out[f"pdac_8102_gse313117_fluxes_nul_s{s}.csv"] = hashlib.sha256(open(p, "rb").read()).hexdigest()
json.dump({"builder": "build_null_894.py", "builder_sha256": "298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683",
           "real": "pdac_8102_gse313117_fluxes.csv", "real_sha256": "6b83243f7ddf26ec2b206373b4f0afaa3808572e336079b4f0ceb0ea999224b7",
           "control": "step", "seeds": list(range(9701, 9711)), "nulls": out},
          open(f"{pdac}/nulls_8105_local_sha256.json", "w"), indent=2)
print("nulls_8105_local_sha256.json écrit : 10 nuls")
EOF
