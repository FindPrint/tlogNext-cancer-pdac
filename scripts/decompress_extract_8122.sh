#!/bin/bash
# §8.122 — décompression reprenable des 312 artefacts GitHub + gunzip + extraction.
# Reprise après redémarrage : saute tout ce qui est déjà fait.
set -u
PDAC=/home/hatch/workspace/runs/pdac-v6
DL=/home/hatch/workspace/browser_downloads/sess-1874117562
LOG=$PDAC/decompress_8122.log
cd "$PDAC" || exit 1
echo "[$(date -u +%FT%TZ)] démarrage/reprise décompression" >> "$LOG"

# 1) unzip : sauter un zip si ses 15 dossiers ont déjà master_results.json ou .gz
nzip=0; nskip=0
for z in "$DL"/*.zip; do
  # dossiers contenus dans le zip
  dirs=$(unzip -l "$z" | awk 'NR>3 && $4 ~ /master_results/ {sub(/\/master_results.*$/,"",$4); print $4}' | sort -u)
  todo=0
  for d in $dirs; do
    if [ ! -f "$d/master_results.json" ] && [ ! -f "$d/master_results.json.gz" ]; then todo=1; break; fi
  done
  if [ "$todo" = "1" ]; then
    unzip -q -o "$z" -d "$PDAC" >> "$LOG" 2>&1
    nzip=$((nzip+1))
  else
    nskip=$((nskip+1))
  fi
done
echo "[$(date -u +%FT%TZ)] unzip: $nzip faits, $nskip sautés" >> "$LOG"

# 2) gunzip : master_results.json.gz -> master_results.json (garde le .gz)
ngz=0
for g in results_fast_gha_8122_*/master_results.json.gz; do
  j="${g%.gz}"
  if [ ! -f "$j" ]; then
    if gunzip -kf "$g" 2>>"$LOG"; then ngz=$((ngz+1)); else echo "ECHEC gunzip $g" >> "$LOG"; fi
  fi
done
echo "[$(date -u +%FT%TZ)] gunzip: $ngz faits" >> "$LOG"

# 3) validation : compte + JSON valides
python3 - >> "$LOG" 2>&1 <<'PYEOF'
import glob, json, sys
files = sorted(glob.glob("results_fast_gha_8122_*/master_results.json"))
print(f"master_results.json GHA présents : {len(files)} / 4680")
bad = 0
for f in files:
    try:
        json.load(open(f))
    except Exception as e:
        bad += 1
        print("JSON INVALIDE", f, e)
print(f"JSON invalides : {bad}")
sys.exit(0 if len(files) == 4680 and bad == 0 else 3)
PYEOF
rc=$?
echo "[$(date -u +%FT%TZ)] validation rc=$rc" >> "$LOG"
if [ "$rc" != "0" ]; then echo "STOP validation" >> "$LOG"; exit 3; fi

# 4) extraction (refuse un lot incomplet)
python3 extract_8122.py >> "$LOG" 2>&1
rc=$?
echo "[$(date -u +%FT%TZ)] extraction rc=$rc" >> "$LOG"
if [ "$rc" != "0" ]; then exit 4; fi

# 5) vérification indépendante (écart 0 exigé)
python3 verify_8122_independent.py >> "$LOG" 2>&1
rc=$?
echo "[$(date -u +%FT%TZ)] vérification indépendante rc=$rc" >> "$LOG"
if [ "$rc" != "0" ]; then exit 5; fi

touch "$PDAC/EXTRACT_8122_DONE"
echo "[$(date -u +%FT%TZ)] TOUT TERMINÉ" >> "$LOG"
