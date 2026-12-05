#!/bin/bash
# Surveillance du lot local §8.110 (10 runs, graines 12181-12190) — relance
# run_lot_parallel2.sh tant que les 10 master_results.json locaux ne sont
# pas présents ; s'arrête d'elle-même quand le lot est terminé.
# Le lanceur est reprenable : chaque relance saute les runs déjà complets,
# un run en échec est retenté, jamais écrasé.
# Lancement : systemd-run --unit=v62-lot-8110-watch --collect \
#   --working-directory=/home/hatch/workspace/runs/pdac-v6 \
#   /bin/bash ./watch_8110.sh
# Marqueur de fin : LOT_8110_DONE (10/10 master_results.json + SHA v6.2 vérifié).
PDAC=/home/hatch/workspace/runs/pdac-v6
V6="/home/hatch/workspace/runs/biophysique-hp35/universal_v6.2.0_cohen.py"
V6_SHA_ATTENDU="f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf"
LOG="$PDAC/watch_8110.log"
cd "$PDAC" || exit 1
for i in $(seq 1 96); do
  n=$(find "$PDAC" -maxdepth 2 -path "$PDAC/results_fast_v62_8110_gse310252_nul_s*/master_results.json" 2>/dev/null | wc -l)
  if [ "$n" -eq 10 ]; then
    V6_SHA=$(sha256sum "$V6" | cut -d' ' -f1)
    echo "WATCH 8110 $(date -u +%Y-%m-%dT%H:%M:%SZ) TERMINEE : 10/10 master_results.json ; V6 SHA $V6_SHA" >> "$LOG"
    if [ "$V6_SHA" = "$V6_SHA_ATTENDU" ]; then
      echo "LOT_8110_DONE 10/10 $(date -u +%Y-%m-%dT%H:%M:%SZ) V6_SHA_OK" > "$PDAC/LOT_8110_DONE"
      exit 0
    else
      echo "WATCH 8110 ALERTE : SHA v6.2 non conforme en fin de lot ($V6_SHA)" >> "$LOG"
      exit 3
    fi
  fi
  if systemctl is-active --quiet v62-lot-8110 2>/dev/null; then
    echo "WATCH 8110 $(date -u +%Y-%m-%dT%H:%M:%SZ) lot en cours ($n/10, tour $i/96)" >> "$LOG"
  else
    echo "WATCH 8110 $(date -u +%Y-%m-%dT%H:%M:%SZ) relance du lot ($n/10, tour $i/96)" >> "$LOG"
    systemd-run --unit=v62-lot-8110 --collect --working-directory="$PDAC" /bin/bash ./run_lot_parallel2.sh tasks_8110.txt logs_8110 >> "$LOG" 2>&1
  fi
  sleep 900
done
echo "WATCH 8110 : 96 tours ecoules (24 h) sans 10/10 — arret, a relancer a la main." >> "$LOG"
exit 1
