#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Surveillance §8.122 : run GitHub 49932351513 + lot local pdac-8122-local.

- Poll le run (1 req / 180 s) ; jobs complets toutes les ~20 min.
- 403 API = arrêt des appels API (marqueur API_403), jamais de contournement.
- Lot local mort incomplet (unité inactive, pas de ligne FIN, <144
  master_results.json) : relance reprenable systemd-run, journalisée.
- Marqueurs dans ~/workspace/runs/pdac-v6/ : WATCH_8122_PORTE_FAIL,
  WATCH_8122_API_403, WATCH_8122_RUN_TERMINE, WATCH_8122_TOUT_TERMINE.
Journal : watch_8122.log.
"""
import json
import os
import subprocess
import time
import urllib.request
import urllib.error

BASE = "/home/hatch/workspace/runs/pdac-v6"
LOG = f"{BASE}/watch_8122.log"
RUN_ID = 49932351513
API = f"https://api.github.com/repos/FindPrint/tlogNext-cancer-pdac/actions/runs/{RUN_ID}"


def log(msg):
    line = f"{time.strftime('%FT%TZ', time.gmtime())} {msg}"
    with open(LOG, "a") as f:
        f.write(line + "\n")
    print(line, flush=True)


def marker(name, content=""):
    with open(f"{BASE}/{name}", "w") as f:
        f.write(content + "\n")


def get(url):
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json",
                                                "User-Agent": "watch-8122"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, json.load(r)
    except urllib.error.HTTPError as e:
        return e.code, None
    except Exception as e:
        return 0, None


def local_count():
    n = 0
    for d in os.listdir(BASE):
        if d.startswith("results_fast_v62_8122_") and os.path.isfile(f"{BASE}/{d}/master_results.json"):
            n += 1
    return n


def local_finished():
    try:
        with open(f"{BASE}/lot_8122.log") as f:
            return "FIN LOT 8122 LOCAL" in f.read()
    except FileNotFoundError:
        return False


def unit_active():
    r = subprocess.run(["systemctl", "is-active", "pdac-8122-local"],
                       capture_output=True, text=True)
    return r.stdout.strip() == "active"


def relaunch_local():
    log("RELANCE lot local (unité inactive, lot incomplet)")
    subprocess.run(["systemd-run", "--unit=pdac-8122-local", "--collect",
                    f"--working-directory={BASE}",
                    "/bin/bash", f"{BASE}/run_lot_8122.sh"],
                   capture_output=True, text=True)


def main():
    log("=== WATCH 8122 START ===")
    api_dead = False
    run_done = False
    cycle = 0
    last_jobs = 0
    while True:
        cycle += 1
        # --- lot local ---
        nloc = local_count()
        fin = local_finished()
        if not fin and nloc < 144 and not unit_active():
            relaunch_local()
        # --- run GitHub ---
        if not api_dead and not run_done:
            code, run = get(API)
            if code == 403:
                api_dead = True
                marker("WATCH_8122_API_403", "403 sur le run ; appels API arrêtés")
                log("API 403 — arrêt des appels API")
            elif code == 200 and run:
                status, concl = run.get("status"), run.get("conclusion")
                if cycle % 7 == 1 or status == "completed":
                    # jobs complets (pagination)
                    jobs = []
                    page = 1
                    while True:
                        c2, d2 = get(f"{API}/jobs?per_page=100&page={page}")
                        if c2 == 403:
                            api_dead = True
                            marker("WATCH_8122_API_403", "403 sur les jobs")
                            log("API 403 jobs — arrêt")
                            break
                        if c2 != 200 or not d2:
                            break
                        jobs.extend(d2.get("jobs", []))
                        if len(d2.get("jobs", [])) < 100:
                            break
                        page += 1
                    if jobs:
                        from collections import Counter
                        c = Counter((j["name"].split(" (")[0], j["status"], j["conclusion"]) for j in jobs)
                        log(f"run {status}/{concl} jobs={len(jobs)} " +
                            " ".join(f"{k[0]}:{k[1]}/{k[2]}={v}" for k, v in sorted(c.items())))
                        for j in jobs:
                            if j["name"] == "porte" and j["status"] == "completed" and j["conclusion"] != "success":
                                marker("WATCH_8122_PORTE_FAIL", f"porte {j['conclusion']}")
                                log("PORTE ECHOUEE — STOP")
                                return
                        last_jobs = len(jobs)
                else:
                    log(f"run {status}/{concl} local={nloc}/144")
                if status == "completed":
                    run_done = True
                    marker("WATCH_8122_RUN_TERMINE", f"conclusion={concl} jobs={last_jobs}")
                    log(f"RUN TERMINE conclusion={concl}")
        # --- fin globale ---
        if run_done and (local_finished() or local_count() >= 144):
            marker("WATCH_8122_TOUT_TERMINE", f"local={local_count()}/144")
            log("TOUT TERMINE")
            return
        if api_dead and (local_finished() or local_count() >= 144):
            log("API morte et lot local terminé — fin surveillance")
            return
        time.sleep(180)


if __name__ == "__main__":
    main()
