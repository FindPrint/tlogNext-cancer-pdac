#!/bin/bash
# Attend la fin de decompress-8122 (STOP validation attendu : 4470 != 4680,
# les 14 artefacts re-téléchargés sont arrivés après le démarrage), puis
# relance decompress_extract_8122.sh (reprenable : unzip des 14 nouveaux,
# gunzip, validation 4680, extraction, vérification).
LOG=/home/hatch/workspace/runs/pdac-v6/decompress_8122.log
echo "[$(date -u +%FT%TZ)] relaunch_8122 : attente fin decompress-8122" >> "$LOG"
while systemctl is-active --quiet decompress-8122; do sleep 20; done
echo "[$(date -u +%FT%TZ)] relaunch_8122 : decompress-8122 terminé, relance du script" >> "$LOG"
exec /bin/bash /home/hatch/workspace/runs/pdac-v6/decompress_extract_8122.sh
