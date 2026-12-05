#!/bin/bash
# Construction des 10 nuls LOCAUX du lot §8.110 (bloc 18, graines 12181-12190).
# Builder gelé build_null_894.py (SHA 298a7791...) avec --control step,
# à partir du CSV réel pdac_8109_gse310252_fluxes.csv (SHA 32e87453...).
# Non-régression s9711 vérifiée avant : reconstruit octet à octet identique
# au fichier §8.109 (SHA 58459e21...).
# Sortie : 10 CSV + nulls_8110_local_sha256.json (SHAs des 10 nuls).
set -u
PDAC=/home/hatch/workspace/runs/pdac-v6
BUILDER="$PDAC/nulls_lot_next/scripts/build_null_894.py"
REAL="$PDAC/pdac_8109_gse310252_fluxes.csv"
cd "$PDAC" || exit 1
for s in $(seq 12181 12190); do
  python3 "$BUILDER" --real "$REAL" --seed "$s" --control step --out "$PDAC/pdac_8109_gse310252_fluxes_nul_s${s}.csv" || { echo "ECHEC graine $s" >&2; exit 1; }
done
python3 - "$PDAC" <<'EOF'
import hashlib, json, sys
pdac = sys.argv[1]
out = {}
for s in range(12181, 12191):
    p = f"{pdac}/pdac_8109_gse310252_fluxes_nul_s{s}.csv"
    out[f"pdac_8109_gse310252_fluxes_nul_s{s}.csv"] = hashlib.sha256(open(p, "rb").read()).hexdigest()
json.dump({"builder": "build_null_894.py", "builder_sha256": "298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683",
           "real": "pdac_8109_gse310252_fluxes.csv", "real_sha256": "32e874537fc6de7ff3120d5882e24bed1c1e30c47bf664014ebbdc8a0e2a19ed",
           "control": "step", "seeds": list(range(12181, 12191)), "nulls": out},
          open(f"{pdac}/nulls_8110_local_sha256.json", "w"), indent=2)
print("nulls_8110_local_sha256.json écrit : 10 nuls")
EOF
