#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Construction des archives checkpoints PDAC §8.124–§8.126.

Méthode (gelée par la tâche du 21 déc. 2026) :
- stream depuis les zips GitHub (master_results.json.gz conservé tel quel,
  octets d'origine) et depuis les dossiers locaux (master_results.json
  gzippé de façon déterministe : gzip niveau 9, mtime=0, nom vide) ;
- parties .tar.gz reproductibles (tar mtime=0, uid/gid=0, gzip externe
  niveau 6, mtime=0), taille cible <= 110 Mio par partie ;
- chemins internes d'origine préservés ; concordance r1b7 (§8.125)
  sous concordance_r1b7/ ;
- réconciliation run par run contre extraction_8124/8125/8126.json :
  identité (rotation, graine/réel, venue, artefact) exactement une fois,
  et 5 métriques (maxsep, s_norm, stabilite, robustesse, sharpness)
  comparées en égalité flottante exacte aux valeurs de l'extraction ;
- aucun original supprimé ni modifié.

Usage : python3 build_archives_8124_8126.py 8124|8125|8126
"""
import sys, os, re, json, gzip, hashlib, zipfile, tarfile, io, glob, time
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
from collections import Counter, defaultdict

BASE = "/home/hatch/workspace/runs/pdac-v6"
DL = "/home/hatch/workspace/browser_downloads"
CAP_BYTES = 110 * 1024 * 1024          # plafond par partie : 110 Mio
CAP_EST = 108 * 1024 * 1024            # seuil d'estimation avant fermeture
OUTER_GZIP_LEVEL = 6
LOCAL_GZIP_LEVEL = 9

METRIC_MAP = {  # clé extraction -> clé master best_config.metrics
    "maxsep": "max_separation",
    "s_norm": "s_norm",
    "stabilite": "stability",
    "robustesse": "robustness",
    "sharpness": "sharpness",
}

def sha256_bytes(b): return hashlib.sha256(b).hexdigest()
def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""): h.update(chunk)
    return h.hexdigest()

def gzip_det(data: bytes, level=LOCAL_GZIP_LEVEL) -> bytes:
    buf = io.BytesIO()
    with gzip.GzipFile(filename="", mode="wb", compresslevel=level, mtime=0, fileobj=buf) as g:
        g.write(data)
    return buf.getvalue()

def artefact_of_zip(zip_path):
    m = re.search(r"(nulls-[^.]+)\.zip$", os.path.basename(zip_path))
    return m.group(1) if m else None

def master_metrics(doc):
    return doc["run_pipeline"]["threshold_metadata"]["threshold_optimization"]["best_config"]["metrics"]

# ---------------------------------------------------------------- sources
SECTIONS = {
    "8124": {
        "extraction": "extraction_8124.json",
        "github_zips": [f"{DL}/sess-2015556366/*8124*.zip"],
        "artefacts_sha": "artefacts_8124_sha.json",
        "expected_total": 603, "expected_github": 564, "expected_local": 39,
    },
    "8125": {
        "extraction": "extraction_8125.json",
        "github_zips": [f"{DL}/sess-3863105574/*.zip", f"{DL}/sess-1985252736/*.zip",
                        f"{DL}/sess-354626607/*.zip"],
        "artefacts_sha": "artefacts_8125_sha.json",
        "artefacts_sha_r1b7": "artefacts_8125_r1b7_sha.json",
        "expected_total": 2412, "expected_github": 2340, "expected_local": 72,
        "expected_concordance": 15,
    },
    "8126": {
        "extraction": "extraction_8126.json",
        "github_zips": [f"{DL}/sess-2015556366/*8126*.zip"],
        "artefacts_sha": "artefacts_8126_sha.json",
        "expected_total": 211, "expected_github": 190, "expected_local": 21,
    },
}

def build_expected(sec, ext):
    """Retourne (expected dict run_id->info, concordance_expected dict)."""
    exp = {}
    if sec in ("8124", "8125"):
        for r, info in ext["rotations"].items():
            exp[f"{sec}/{r}/reel"] = {"rotation": r, "seed": None, "venue": "local",
                                      "artefact": None, "metrics": {k: info["reel"][k] for k in METRIC_MAP},
                                      "controle": info["controle"], "cible": info["cible"], "csv": info["csv"]}
            for s in info["venues"]["local"]:
                d = info["nuls_detail"][f"s{s}"]
                assert d["venue"] == "local", (r, s, d["venue"])
                exp[f"{sec}/{r}/s{s}"] = {"rotation": r, "seed": s, "venue": "local",
                                          "artefact": None, "metrics": {k: d[k] for k in METRIC_MAP},
                                          "controle": info["controle"], "cible": info["cible"], "csv": info["csv"]}
            for s in info["venues"]["github"]:
                d = info["nuls_detail"][f"s{s}"]
                assert d["venue"] == "github", (r, s, d["venue"])
                exp[f"{sec}/{r}/s{s}"] = {"rotation": r, "seed": s, "venue": "github",
                                          "artefact": d.get("artefact"), "metrics": {k: d[k] for k in METRIC_MAP},
                                          "controle": info["controle"], "cible": info["cible"], "csv": info["csv"]}
    else:  # 8126
        exp[f"{sec}/reel"] = {"rotation": None, "seed": None, "venue": "local", "artefact": None,
                              "metrics": {k: ext["reel"][k] for k in METRIC_MAP},
                              "controle": ext["controle"], "cible": ext["cible"], "csv": ext["csv"]}
        for sk, d in ext["nuls_detail"].items():
            s = int(sk[1:])
            exp[f"{sec}/s{s}"] = {"rotation": None, "seed": s, "venue": d["venue"], "artefact": None,
                                  "metrics": {k: d[k] for k in METRIC_MAP},
                                  "controle": ext["controle"], "cible": ext["cible"], "csv": ext["csv"]}
    conc = {}
    if sec == "8125":
        for s in range(23311, 23326):
            d = ext["rotations"]["r1"]["nuls_detail"][f"s{s}"]
            conc[f"8125/r1/s{s}#concordance"] = {"rotation": "r1", "seed": s, "venue": "local_concordance",
                                                "artefact": None, "metrics": {k: d[k] for k in METRIC_MAP},
                                                "controle": "CLDN18", "cible": "PGC",
                                                "csv": ext["rotations"]["r1"]["csv"]}
    return exp, conc

def build_actual(sec, cfg):
    """Entrées réelles : liste de dicts (run_id, source...). Lève sur doublon."""
    entries = []
    seen = {}
    def add(e):
        rid = e["run_id"]
        if rid in seen:
            raise SystemExit(f"DOUBLON run_id {rid} : {seen[rid]} vs {e}")
        seen[rid] = e
        entries.append(e)
    # GitHub zips
    zip_records = []
    for pat in cfg["github_zips"]:
        for zp in sorted(glob.glob(pat)):
            zf = zipfile.ZipFile(zp)
            art = artefact_of_zip(zp)
            n = 0
            for name in zf.namelist():
                if not name.endswith("/master_results.json.gz"):
                    raise SystemExit(f"entrée zip inattendue {zp} :: {name}")
                if sec in ("8124", "8125"):
                    m = re.match(rf"results_fast_gha_{sec}_(r\d+)_nul_s(\d+)/master_results\.json\.gz$", name)
                    if not m: raise SystemExit(f"nom GitHub illisible {name}")
                    rid = f"{sec}/{m.group(1)}/s{m.group(2)}"
                    rot, seed = m.group(1), int(m.group(2))
                else:
                    m = re.match(rf"results_fast_gha_{sec}_nul_s(\d+)/master_results\.json\.gz$", name)
                    if not m: raise SystemExit(f"nom GitHub illisible {name}")
                    rid = f"{sec}/s{m.group(1)}"
                    rot, seed = None, int(m.group(1))
                add({"run_id": rid, "rotation": rot, "seed": seed, "venue": "github",
                     "artefact": art, "internal_path": name, "kind": "github",
                     "zip_path": zp, "zip_entry": name,
                     "gz_size_hint": zf.getinfo(name).file_size})
                n += 1
            zip_records.append({"path": zp, "artefact": art, "n_masters": n})
    # Locaux
    tronque = []
    for d in sorted(glob.glob(os.path.join(BASE, f"results_fast_v62_{sec}_*"))):
        name = os.path.basename(d)
        if "TRONQUE" in name:
            tronque.append(name); continue
        mp = os.path.join(d, "master_results.json")
        if not os.path.isfile(mp):
            raise SystemExit(f"master_results.json manquant dans {name}")
        if sec in ("8124", "8125"):
            m = re.match(rf"results_fast_v62_{sec}_(r\d+)_.+?(?:_nul_s(\d+))?$", name)
            if not m: raise SystemExit(f"nom local illisible {name}")
            rot = m.group(1); seed = int(m.group(2)) if m.group(2) else None
            if sec == "8125" and seed is not None and 23311 <= seed <= 23325:
                rid = f"8125/r1/s{seed}#concordance"
                add({"run_id": rid, "rotation": "r1", "seed": seed, "venue": "local_concordance",
                     "artefact": None, "internal_path": f"concordance_r1b7/{name}/master_results.json.gz",
                     "kind": "local", "dir": name, "master_path": mp})
            else:
                rid = f"{sec}/{rot}/reel" if seed is None else f"{sec}/{rot}/s{seed}"
                add({"run_id": rid, "rotation": rot, "seed": seed, "venue": "local",
                     "artefact": None, "internal_path": f"{name}/master_results.json.gz",
                     "kind": "local", "dir": name, "master_path": mp})
        else:
            m = re.match(rf"results_fast_v62_{sec}_cptac(?:_nul_s(\d+))?$", name)
            if not m: raise SystemExit(f"nom local illisible {name}")
            seed = int(m.group(1)) if m.group(1) else None
            rid = f"{sec}/reel" if seed is None else f"{sec}/s{seed}"
            add({"run_id": rid, "rotation": None, "seed": seed, "venue": "local",
                 "artefact": None, "internal_path": f"{name}/master_results.json.gz",
                 "kind": "local", "dir": name, "master_path": mp})
    return entries, zip_records, tronque

def sort_key(e):
    rot = e["rotation"]
    rot_i = int(rot[1:]) if rot else 0
    conc = 1 if e["venue"] == "local_concordance" else 0
    seed_k = 0 if e["seed"] is None else e["seed"]
    return (conc, rot_i, seed_k, e["run_id"])

# ---------------------------------------------------------------- build
def main(sec):
    cfg = SECTIONS[sec]
    t_start = time.time()
    ext_path = os.path.join(BASE, cfg["extraction"])
    ext = json.load(open(ext_path))
    expected, conc_expected = build_expected(sec, ext)
    all_expected = dict(expected); all_expected.update(conc_expected)
    entries, zip_records, tronque = build_actual(sec, cfg)

    # --- réconciliation d'identité (arrêt si écart) ---
    act_ids = [e["run_id"] for e in entries]
    exp_ids = set(all_expected)
    missing = sorted(exp_ids - set(act_ids))
    extra = sorted(set(act_ids) - exp_ids)
    dups = [k for k, v in Counter(act_ids).items() if v > 1]
    venue_mismatch, artefact_mismatch = [], []
    for e in entries:
        x = all_expected.get(e["run_id"])
        if x is None: continue
        if e["venue"] != x["venue"]: venue_mismatch.append(e["run_id"])
        if x["artefact"] is not None and e["artefact"] != x["artefact"]:
            artefact_mismatch.append((e["run_id"], e["artefact"], x["artefact"]))
    n_github = sum(1 for e in entries if e["venue"] == "github")
    n_local = sum(1 for e in entries if e["venue"] == "local")
    n_conc = sum(1 for e in entries if e["venue"] == "local_concordance")
    print(f"[{sec}] attendus fusion={len(expected)} concordance={len(conc_expected)} | "
          f"réels github={n_github} local={n_local} concordance={n_conc} total={len(entries)}", flush=True)
    print(f"[{sec}] manquants={missing} en_trop={extra} doublons={dups} "
          f"venue_mismatch={venue_mismatch} artefact_mismatch={artefact_mismatch}", flush=True)
    if missing or extra or dups or venue_mismatch or artefact_mismatch:
        print(f"ARRÊT §{sec} : écart de réconciliation d'identité, aucune archive écrite.")
        sys.exit(2)
    if n_github != cfg["expected_github"] or n_local != cfg["expected_local"] or len(expected) != cfg["expected_total"]:
        print(f"ARRÊT §{sec} : comptes inattendus github={n_github}/{cfg['expected_github']} "
              f"local={n_local}/{cfg['expected_local']} fusion={len(expected)}/{cfg['expected_total']}")
        sys.exit(2)
    if sec == "8125" and n_conc != cfg["expected_concordance"]:
        print(f"ARRÊT §8125 : concordance={n_conc}/{cfg['expected_concordance']}"); sys.exit(2)

    # SHA des zips sources + croisement avec les registres artefacts_*_sha.json
    zip_sha = {}
    for zr in zip_records:
        zr["sha256"] = sha256_file(zr["path"]); zr["octets"] = os.path.getsize(zr["path"])
        zip_sha[zr["artefact"]] = zr["sha256"]
    artefact_cross = {"compares": 0, "ecarts": []}
    zip_sha_by_file = {os.path.basename(zr["path"]): zr["sha256"] for zr in zip_records}
    def crosscheck(fname, sha_key):
        p = os.path.join(BASE, fname)
        if not os.path.isfile(p): return
        reg = json.load(open(p))
        for art, rec in reg.get("artefacts", {}).items():
            ref = rec.get(sha_key) or rec.get("sha256") or rec.get("sha256_zip")
            base = rec.get("fichier_telecharge")
            ours = zip_sha_by_file.get(base) if base else zip_sha.get(art)
            if ours and ref:
                artefact_cross["compares"] += 1
                if ours != ref:
                    artefact_cross["ecarts"].append({"artefact": art, "fichier": base, "zip_sha256": ours, "registre_sha256": ref})
    crosscheck(cfg["artefacts_sha"], "sha256")
    if sec == "8125": crosscheck(cfg["artefacts_sha_r1b7"], "sha256_zip")
    print(f"[{sec}] zips sources={len(zip_records)} croisement registres SHA : "
          f"{artefact_cross['compares']} comparés, {len(artefact_cross['ecarts'])} écart(s)", flush=True)

    # --- écriture des parties (dossier temporaire puis renommage) ---
    out_dir = os.path.join(BASE, f"archive_{sec}")
    tmp_dir = os.path.join(BASE, f"archive_{sec}.tmp_build")
    if os.path.exists(out_dir):
        print(f"ARRÊT : {out_dir} existe déjà, rien écrasé."); sys.exit(3)
    os.makedirs(tmp_dir, exist_ok=False)

    entries.sort(key=sort_key)
    zip_cache = {}
    def github_gz(e):
        if e["zip_path"] not in zip_cache: zip_cache[e["zip_path"]] = zipfile.ZipFile(e["zip_path"])
        return zip_cache[e["zip_path"]].read(e["zip_entry"])

    parts = []           # {file, runs:[run_id], est}
    runs_report = []
    score_mismatches = []          # fusion
    conc_score = {k: 0 for k in METRIC_MAP}   # concordance : égalités exactes par champ
    conc_mismatches = []
    metadata_warnings = []
    gh_json_sha = {}               # run_id github -> sha du JSON décompressé (pour concordance)

    part_idx = 0
    tar = None; raw_f = None; gz_f = None; cur_est = 0; cur_runs = []
    def open_part():
        nonlocal part_idx, tar, raw_f, gz_f, cur_est, cur_runs
        part_idx += 1
        fname = f"archive_{sec}_part{part_idx:02d}.tar.gz"
        raw_f = open(os.path.join(tmp_dir, fname), "wb")
        gz_f = gzip.GzipFile(filename="", mode="wb", compresslevel=OUTER_GZIP_LEVEL, mtime=0, fileobj=raw_f)
        tar = tarfile.open(fileobj=gz_f, mode="w|", format=tarfile.PAX_FORMAT)
        cur_est = 0; cur_runs = []
        return fname
    def close_part():
        nonlocal tar, gz_f, raw_f
        tar.close(); gz_f.close(); raw_f.close()
        parts.append({"file": f"archive_{sec}_part{part_idx:02d}.tar.gz", "runs": list(cur_runs)})
    cur_fname = open_part()

    for i, e in enumerate(entries):
        x = all_expected[e["run_id"]]
        if e["kind"] == "github":
            gz_bytes = github_gz(e)
            json_bytes = gzip.decompress(gz_bytes)
            src_ref = f"{e['zip_path']}::{e['zip_entry']}"
            src_json_sha = None
        else:
            json_bytes = open(e["master_path"], "rb").read()
            src_json_sha = sha256_bytes(json_bytes)
            gz_bytes = gzip_det(json_bytes)
            src_ref = e["master_path"]
        doc = json.loads(json_bytes)
        mets = master_metrics(doc)
        # vérification des 5 métriques contre l'extraction
        bad = []
        for ek, mk in METRIC_MAP.items():
            if float(mets[mk]) != float(x["metrics"][ek]):
                bad.append({"champ": ek, "master": mets[mk], "extraction": x["metrics"][ek]})
        if e["venue"] == "local_concordance":
            for ek, mk in METRIC_MAP.items():
                if float(mets[mk]) == float(x["metrics"][ek]): conc_score[ek] += 1
            if bad: conc_mismatches.append({"run_id": e["run_id"], "champs": bad})
        elif bad:
            score_mismatches.append({"run_id": e["run_id"], "champs": bad})
        # métadonnées : contrôle/cible
        md = doc.get("metadata", {})
        if sec != "8126":
            if md.get("control") != x["controle"] or md.get("target") != x["cible"]:
                metadata_warnings.append({"run_id": e["run_id"], "control": md.get("control"),
                                          "target": md.get("target"), "attendu": [x["controle"], x["cible"]]})
        else:
            if md.get("target") != x["cible"]:
                metadata_warnings.append({"run_id": e["run_id"], "target": md.get("target"), "attendu": x["cible"]})
        if e["venue"] == "github":
            gh_json_sha[e["run_id"]] = sha256_bytes(json_bytes)
        # packing
        est = len(gz_bytes) + 1024
        if cur_runs and cur_est + est > CAP_EST:
            close_part(); cur_fname = open_part()
        ti = tarfile.TarInfo(name=e["internal_path"])
        ti.size = len(gz_bytes); ti.mtime = 0; ti.mode = 0o644; ti.uid = 0; ti.gid = 0; ti.uname = ""; ti.gname = ""
        tar.addfile(ti, io.BytesIO(gz_bytes))
        cur_est += est; cur_runs.append(e["run_id"])
        runs_report.append({
            "run_id": e["run_id"], "rotation": e["rotation"], "graine": e["seed"], "venue": e["venue"],
            "artefact": e["artefact"], "chemin_interne": e["internal_path"], "partie": cur_fname,
            "source": src_ref, "gz_sha256": sha256_bytes(gz_bytes), "gz_octets": len(gz_bytes),
            "json_sha256": sha256_bytes(json_bytes), "json_octets": len(json_bytes),
            "json_source_sha256": src_json_sha,
            "maxsep": mets["max_separation"],
        })
        if (i + 1) % 200 == 0:
            print(f"[{sec}] {i+1}/{len(entries)} runs archivés, partie {part_idx}", flush=True)
    close_part()
    for zf in zip_cache.values(): zf.close()

    # tailles + SHA des parties, plafond 110 Mio
    for p in parts:
        fp = os.path.join(tmp_dir, p["file"])
        p["octets"] = os.path.getsize(fp); p["sha256"] = sha256_file(fp); p["n_runs"] = len(p["runs"])
        if p["octets"] > CAP_BYTES:
            print(f"ARRÊT : {p['file']} = {p['octets']} octets > plafond {CAP_BYTES}"); sys.exit(4)
    print(f"[{sec}] parties={len(parts)} tailles={[p['octets'] for p in parts]}", flush=True)

    # SHA256SUMS.txt (noms nus, vérifiable par sha256sum -c dans le dossier)
    sums_path = os.path.join(tmp_dir, "SHA256SUMS.txt")
    with open(sums_path, "w", encoding="utf-8") as f:
        for p in parts: f.write(f"{p['sha256']}  {p['file']}\n")
    sums_sha = sha256_file(sums_path)

    # --- vérification : réouverture des parties, membres + SHA internes ---
    expected_members = {r["chemin_interne"]: r for r in runs_report}
    seen_members = Counter(); inner_sha_bad = []
    for p in parts:
        with tarfile.open(os.path.join(tmp_dir, p["file"]), "r:gz") as tf:
            for m in tf:
                if not m.isfile(): continue
                seen_members[m.name] += 1
                data = tf.extractfile(m).read()
                exp_r = expected_members.get(m.name)
                if exp_r is None or sha256_bytes(data) != exp_r["gz_sha256"]:
                    inner_sha_bad.append(m.name)
    member_missing = sorted(set(expected_members) - set(seen_members))
    member_dups = sorted(k for k, v in seen_members.items() if v > 1)
    print(f"[{sec}] réouverture : membres={sum(seen_members.values())} manquants={len(member_missing)} "
          f"doublons={len(member_dups)} sha_internes_ecarts={len(inner_sha_bad)}", flush=True)

    # concordance : JSON décompressé local vs GitHub (octets)
    conc_json = []
    if sec == "8125":
        for r in runs_report:
            if r["venue"] == "local_concordance":
                gh_rid = f"8125/r1/s{r['graine']}"
                conc_json.append({"graine": r["graine"],
                                  "json_octets_egaux": gh_json_sha.get(gh_rid) == r["json_sha256"],
                                  "json_sha256_local": r["json_sha256"],
                                  "json_sha256_github": gh_json_sha.get(gh_rid)})

    os.rename(tmp_dir, out_dir)

    now = datetime.now(ZoneInfo("America/Toronto"))
    ecarts = []
    if sec == "8126":
        ecarts.append("extraction_8126.json : n_scores=211 runs distincts (1 réel + 210 nuls) ; "
                      "comptage en emplacements de score = 212 (porte 11 = réel + 10 nuls s26001–s26010 ; "
                      "jugement 201 = réel + 200 nuls s26011–s26210) — le réel est compté dans les deux "
                      "emplacements, archivé une seule fois. Aucun écart de run.")
    if tronque:
        ecarts.append(f"dossiers TRONQUE exclus de l'archive (règle : sans suffixe TRONQUE) : {tronque} ; "
                      "les dossiers homologues complets sont archivés.")
    if sec == "8125":
        ecarts.append("concordance r1b7 : les 15 runs locaux s23311–s23325 sont une production de "
                      "concordance séparée (sous concordance_r1b7/) ; la fusion 2 412 compte les "
                      "versions GitHub b7a/b/c de ces graines une seule fois.")
    report = {
        "archive": f"archive_{sec}", "section": {"8124": "§8.124", "8125": "§8.125", "8126": "§8.126"}[sec],
        "construite_le": now.isoformat(),
        "constructeur": {"script": "build_archives_8124_8126.py",
                         "script_sha256": sha256_file(os.path.join(BASE, "build_archives_8124_8126.py")),
                         "methode": "stream depuis les zips GitHub (master_results.json.gz tel quel) et les "
                                    "dossiers locaux (master_results.json gzippé niveau 9, mtime=0) ; "
                                    "parties tar.gz reproductibles (tar mtime=0 uid/gid=0, gzip externe "
                                    "niveau 6 mtime=0), plafond 110 Mio/partie ; aucun original supprimé"},
        "sources": {
            "extraction": {"fichier": cfg["extraction"], "sha256": sha256_file(ext_path),
                           "protocole_sha256": ext.get("protocole_sha256"),
                           "run_github": ext.get("run_github"), "n_scores": ext.get("n_scores"),
                           "venues": ext.get("venues")},
            "zips_github": zip_records,
            "croisement_registres_artefacts_sha": artefact_cross,
            "dossiers_locaux_exclus_tronque": tronque,
        },
        "comptes": {"attendus_fusion": len(expected), "attendus_concordance": len(conc_expected),
                    "github": n_github, "locaux": n_local, "concordance_locaux": n_conc,
                    "total_archive": len(entries),
                    "par_rotation": dict(Counter((e["rotation"] or "cptac") for e in entries))},
        "reconciliation": {
            "identite": {"manquants": missing, "en_trop": extra, "doublons": dups,
                         "venue_mismatch": venue_mismatch, "artefact_mismatch": artefact_mismatch,
                         "verdict": "chaque run de l'extraction présent exactement une fois" if not (missing or extra or dups or venue_mismatch or artefact_mismatch) else "ÉCART"},
            "scores_fusion": {"champs_compares": list(METRIC_MAP), "n_runs_compares": len(expected),
                              "n_ecarts": len(score_mismatches), "ecarts": score_mismatches,
                              "methode": "best_config.metrics du master vs extraction, égalité flottante exacte"},
            "metadonnees_controle_cible": {"n_avertissements": len(metadata_warnings), "avertissements": metadata_warnings},
            "concordance_r1b7": ({"n_runs": n_conc, "egalites_exactes_par_champ_sur_15": conc_score,
                                  "ecarts_champs": conc_mismatches, "json_decompresse": conc_json,
                                  "note": "comparaison des masters locaux de concordance aux valeurs "
                                          "d'extraction (issues des masters GitHub b7a/b/c de la fusion)"}
                                 if sec == "8125" else None),
        },
        "parties": parts,
        "sha256sums_txt_sha256": sums_sha,
        "totaux": {"n_parties": len(parts), "octets_parties": sum(p["octets"] for p in parts),
                   "octets_gz_internes": sum(r["gz_octets"] for r in runs_report),
                   "octets_json_decompresses": sum(r["json_octets"] for r in runs_report)},
        "verification": {
            "plafond_110_mio": all(p["octets"] <= CAP_BYTES for p in parts),
            "reouverture_parties": {"membres_lus": sum(seen_members.values()),
                                    "membres_manquants": member_missing,
                                    "membres_en_doublon": member_dups,
                                    "sha256_internes_ecarts": inner_sha_bad},
            "sha256sum_c": "à exécuter : cd archive_%s && sha256sum -c SHA256SUMS.txt (résultat consigné après coup)" % sec,
        },
        "ecarts_nommes": ecarts,
        "duree_construction_s": round(time.time() - t_start, 1),
        "runs": runs_report,
    }
    rep_path = os.path.join(BASE, f"archive_{sec}_report.json")
    with open(rep_path, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=1)
    print(f"[{sec}] rapport écrit : {rep_path} sha256={sha256_file(rep_path)}", flush=True)
    print(f"[{sec}] scores fusion écarts={len(score_mismatches)} avertissements métadonnées={len(metadata_warnings)} "
          f"concordance égalités={conc_score if sec=='8125' else '-'}", flush=True)
    print(f"[{sec}] TERMINÉ en {round(time.time()-t_start,1)} s", flush=True)

if __name__ == "__main__":
    main(sys.argv[1])
