#!/bin/bash
LOG=/home/hatch/workspace/runs/pdac-v6/watch_8122.log
while true; do
  curl -s "https://api.github.com/repos/FindPrint/tlogNext-cancer-pdac/actions/runs/49929779849" -o /tmp/r8122.json
  curl -s "https://api.github.com/repos/FindPrint/tlogNext-cancer-pdac/actions/runs/49929779849/jobs?per_page=100&page=1" -o /tmp/j8122_1.json
  curl -s "https://api.github.com/repos/FindPrint/tlogNext-cancer-pdac/actions/runs/49929779849/jobs?per_page=100&page=2" -o /tmp/j8122_2.json
  curl -s "https://api.github.com/repos/FindPrint/tlogNext-cancer-pdac/actions/runs/49929779849/jobs?per_page=100&page=3" -o /tmp/j8122_3.json
  curl -s "https://api.github.com/repos/FindPrint/tlogNext-cancer-pdac/actions/runs/49929779849/jobs?per_page=100&page=4" -o /tmp/j8122_4.json
  python3 - <<'PY' >> "$LOG" 2>&1
import json, datetime
from collections import Counter
r=json.load(open('/tmp/r8122.json'))
jobs=[]
for p in (1,2,3,4):
    try: jobs+=json.load(open(f'/tmp/j8122_{p}.json'))['jobs']
    except Exception: pass
c=Counter((j['status'],j['conclusion']) for j in jobs)
print(datetime.datetime.utcnow().isoformat(), 'run:', r.get('status'), r.get('conclusion'), 'jobs:', len(jobs), dict(c), flush=True)
PY
  ST=$(python3 -c "import json;print(json.load(open('/tmp/r8122.json')).get('status'))")
  if [ "$ST" = "completed" ]; then echo "RUN COMPLETED $(date -u)" >> "$LOG"; break; fi
  sleep 240
done
