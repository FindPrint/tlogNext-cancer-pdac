#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Construction de l'archive checkpoints PDAC §8.129 (même mécanique que §8.127,
build_archive_8127.py, dont ce script est l'adaptation §8.129).

Méthode :
- stream depuis les zips GitHub (master_results.json.gz conservé tel quel,
  octets d'origine) et depuis les dossiers locaux (master_results.json
  gzippé de façon déterministe : gzip niveau 9, mtime=0, nom vide) ;
- parties .tar.gz reproductibles (tar mtime=0, uid/gid=0, gzip externe
  niveau 6, mtime=0), taille cible <= 110 Mio par partie ;
- chemins internes d'origine préservés ;
- réconciliation run par run contre extraction_8129.json :
  identité (rotation, graine/réel, venue, artefact) exactement une fois,
  graines 28001-30000 couvertes sans doublon ni manquant, et 5 métriques
  (maxsep, s_norm, stabilite, robustesse, sharpness) comparées en égalité
  flottante exacte aux valeurs de l'extraction, avant archivage puis par
  réouverture des parties ;
- inventaire strict avant écriture : 390 zips nulls-8129-r{0..9}-b{0..38}
  uniques croisés contre artefacts_8129_sha.json (nom, fichier, dossier,
  SHA, octets, graines), 60 dossiers locaux (10 réels + 50 ancres) ;
- aucun original supprimé ni modifié.

Usage : nice -n 10 python3 build_archive_8129.py
"""
import os, re, json, gzip, hashlib, zipfile, tarfile, io, glob, time, subprocess, sys
from datetime import datetime
from zoneinfo import ZoneInfo
from collections import Counter

BASE = "/home/hatch/workspace/runs/pdac-v6"
DL = "/home/hatch/workspace/browser_downloads"
SEC = "8129"
CAP_BYTES = 110 * 1024 * 1024          # plafond par partie : 110 Mio
CAP_EST = 108 * 1024 * 1024            # seuil d'estimation avant fermeture
OUTER_GZIP_LEVEL = 6
LOCAL_GZIP_LEVEL = 9
RUN_GITHUB = 51043557171               # section_8.129_gdc_profondeur.md
CONTROLES = ["pgc", "muc17", "mucl3", "cr2", "krt20",
             "muc2", "gstm1", "ceacam5", "clca1", "muc16"]  # r0..r9, en minuscules
SESS_ATTENDUS = {"sess-72151087": 2, "sess-279743439": 50, "sess-1893144153": 338}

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
def build_expected(ext):
    exp = {}
    for r, info in ext["rotations"].items():
        exp[f"{SEC}/{r}/reel"] = {"rotation": r, "seed": None, "venue": "local",
                                  "artefact": None, "metrics": {k: info["reel"][k] for k in METRIC_MAP},
                                  "controle": info["controle"], "cible": info["cible"], "csv": info["csv"]}
        for s in info["venues"]["local"]:
            d = info["nuls_detail"][f"s{s}"]
            assert d["venue"] == "local", (r, s, d["venue"])
            exp[f"{SEC}/{r}/s{s}"] = {"rotation": r, "seed": s, "venue": "local",
                                      "artefact": None, "metrics": {k: d[k] for k in METRIC_MAP},
                                      "controle": info["controle"], "cible": info["cible"], "csv": info["csv"]}
        for s in info["venues"]["github"]:
            d = info["nuls_detail"][f"s{s}"]
            assert d["venue"] == "github", (r, s, d["venue"])
            exp[f"{SEC}/{r}/s{s}"] = {"rotation": r, "seed": s, "venue": "github",
                                      "artefact": d.get("artefact"), "metrics": {k: d[k] for k in METRIC_MAP},
                                      "controle": info["controle"], "cible": info["cible"], "csv": info["csv"]}
    return exp

def build_actual():
    """Entrées réelles : liste de dicts (run_id, source...). Lève sur doublon."""
    entries = []
    seen = {}
    def add(e):
        rid = e["run_id"]
        if rid in seen:
            raise SystemExit(f"DOUBLON run_id {rid} : {seen[rid]} vs {e}")
        seen[rid] = e
        entries.append(e)
    # GitHub zips : tous les sess-*, filtrés sur le nom d'artefact §8.129
    zip_records = []
    for zp in sorted(glob.glob(f"{DL}/sess-*/*nulls-{SEC}-*.zip")):
        zf = zipfile.ZipFile(zp)
        art = artefact_of_zip(zp)
        n = 0; graines = []
        for name in zf.namelist():
            if not name.endswith("/master_results.json.gz"):
                raise SystemExit(f"entrée zip inattendue {zp} :: {name}")
            m = re.match(rf"results_fast_gha_{SEC}_(r\d+)_nul_s(\d+)/master_results\.json\.gz$", name)
            if not m: raise SystemExit(f"nom GitHub illisible {name}")
            rid = f"{SEC}/{m.group(1)}/s{m.group(2)}"
            add({"run_id": rid, "rotation": m.group(1), "seed": int(m.group(2)), "venue": "github",
                 "artefact": art, "internal_path": name, "kind": "github",
                 "zip_path": zp, "zip_entry": name,
                 "gz_size_hint": zf.getinfo(name).file_size})
            n += 1; graines.append(int(m.group(2)))
        zf.close()
        zip_records.append({"path": zp, "artefact": art, "n_masters": n, "graines": sorted(graines)})
    # Locaux
    tronque = []
    for d in sorted(glob.glob(os.path.join(BASE, f"results_fast_v62_{SEC}_*"))):
        name = os.path.basename(d)
        if "TRONQUE" in name:
            tronque.append(name); continue
        mp = os.path.join(d, "master_results.json")
        if not os.path.isfile(mp):
            raise SystemExit(f"master_results.json manquant dans {name}")
        m = re.match(rf"results_fast_v62_{SEC}_(r\d+)_.+?(?:_nul_s(\d+))?$", name)
        if not m: raise SystemExit(f"nom local illisible {name}")
        rot = m.group(1); seed = int(m.group(2)) if m.group(2) else None
        rid = f"{SEC}/{rot}/reel" if seed is None else f"{SEC}/{rot}/s{seed}"
        add({"run_id": rid, "rotation": rot, "seed": seed, "venue": "local",
             "artefact": None, "internal_path": f"{name}/master_results.json.gz",
             "kind": "local", "dir": name, "master_path": mp})
    return entries, zip_records, tronque

def sort_key(e):
    rot_i = int(e["rotation"][1:])
    seed_k = 0 if e["seed"] is None else e["seed"]
    return (rot_i, seed_k, e["run_id"])

# ---------------------------------------------------------------- build
def main():
    t_start = time.time()
    ext_path = os.path.join(BASE, "extraction_8129.json")
    ext = json.load(open(ext_path))
    expected = build_expected(ext)
    entries, zip_records, tronque = build_actual()

    # --- réconciliation d'identité (arrêt si écart) ---
    act_ids = [e["run_id"] for e in entries]
    missing = sorted(set(expected) - set(act_ids))
    extra = sorted(set(act_ids) - set(expected))
    dups = [k for k, v in Counter(act_ids).items() if v > 1]
    venue_mismatch, artefact_mismatch = [], []
    for e in entries:
        x = expected.get(e["run_id"])
        if x is None: continue
        if e["venue"] != x["venue"]: venue_mismatch.append(e["run_id"])
        if x["artefact"] is not None and e["artefact"] != x["artefact"]:
            artefact_mismatch.append((e["run_id"], e["artefact"], x["artefact"]))
    n_github = sum(1 for e in entries if e["venue"] == "github")
    n_local = sum(1 for e in entries if e["venue"] == "local")
    graines = sorted(e["seed"] for e in entries if e["seed"] is not None)
    graines_att = list(range(28001, 30001))
    graines_manquantes = sorted(set(graines_att) - set(graines))
    graines_doublons = sorted(k for k, v in Counter(graines).items() if v > 1)
    print(f"[{SEC}] attendus={len(expected)} | réels github={n_github} local={n_local} "
          f"total={len(entries)} graines={len(graines)} "
          f"[{graines[0]}..{graines[-1]}] manquantes={graines_manquantes} doublons={graines_doublons}",
          flush=True)
    print(f"[{SEC}] manquants={missing} en_trop={extra} doublons={dups} "
          f"venue_mismatch={venue_mismatch} artefact_mismatch={artefact_mismatch}", flush=True)
    if missing or extra or dups or venue_mismatch or artefact_mismatch \
       or graines != graines_att:
        print(f"ARRÊT §{SEC} : écart de réconciliation d'identité, aucune archive écrite.")
        sys.exit(2)
    if n_github != 1950 or n_local != 60 or len(expected) != 2010:
        print(f"ARRÊT §{SEC} : comptes inattendus github={n_github}/1950 "
              f"local={n_local}/60 attendus={len(expected)}/2010")
        sys.exit(2)

    # SHA des zips sources + croisement avec artefacts_8129_sha.json
    zip_sha = {}
    for zr in zip_records:
        zr["sha256"] = sha256_file(zr["path"]); zr["octets"] = os.path.getsize(zr["path"])
        zip_sha[zr["artefact"]] = zr["sha256"]
    reg_path = os.path.join(BASE, "artefacts_8129_sha.json")
    reg = json.load(open(reg_path))
    artefact_cross = {"compares": 0, "ecarts": []}
    zip_sha_by_file = {os.path.basename(zr["path"]): zr["sha256"] for zr in zip_records}
    for art, rec in reg.get("artefacts", {}).items():
        ref = rec.get("sha256")
        base = rec.get("fichier_telecharge")
        ours = zip_sha_by_file.get(base) if base else zip_sha.get(art)
        if ours and ref:
            artefact_cross["compares"] += 1
            if ours != ref:
                artefact_cross["ecarts"].append({"artefact": art, "fichier": base,
                                                  "zip_sha256": ours, "registre_sha256": ref})
    print(f"[{SEC}] zips sources={len(zip_records)} croisement registre SHA : "
          f"{artefact_cross['compares']} comparés, {len(artefact_cross['ecarts'])} écart(s)", flush=True)

    # --- inventaire strict §8.129 (arrêt avant écriture si écart) ---
    problemes = []
    attendu_art = {f"nulls-8129-r{r}-b{b}" for r in range(10) for b in range(39)}
    noms_art = [zr["artefact"] for zr in zip_records]
    if len(zip_records) != 390: problemes.append(f"zips={len(zip_records)}/390")
    if set(noms_art) != attendu_art:
        problemes.append(f"artefacts manquants={sorted(attendu_art-set(noms_art))} "
                         f"en_trop={sorted(set(noms_art)-attendu_art)}")
    dups_art = sorted(k for k, v in Counter(noms_art).items() if v > 1)
    if dups_art: problemes.append(f"artefacts en doublon={dups_art}")
    if set(reg.get("artefacts", {})) != attendu_art:
        problemes.append("registre artefacts_8129_sha.json : ensemble != 390 attendus")
    if reg.get("n_artefacts") != 390 or reg.get("n_runs_total") != 1950 \
       or reg.get("graines_manquantes") not in (0, []) or reg.get("graines_en_doublon") not in (0, []):
        problemes.append(f"registre en-tête inattendu : "
                         f"{ {k: reg.get(k) for k in ('n_artefacts','n_runs_total','graines_manquantes','graines_en_doublon')} }")
    par_dossier = Counter(os.path.basename(os.path.dirname(zr["path"])) for zr in zip_records)
    if dict(par_dossier) != SESS_ATTENDUS:
        problemes.append(f"répartition dossiers={dict(par_dossier)} != {SESS_ATTENDUS}")
    for zr in zip_records:
        rec = reg["artefacts"].get(zr["artefact"], {})
        m = re.match(r"nulls-8129-r(\d+)-b(\d+)$", zr["artefact"])
        r_i, b_i = int(m.group(1)), int(m.group(2))
        base_graine = 28006 + 200 * r_i + 5 * b_i
        graines_att_zip = list(range(base_graine, base_graine + 5))
        checks = {
            "fichier_telecharge": os.path.basename(zr["path"]),
            "dossier": os.path.basename(os.path.dirname(zr["path"])),
            "sha256": zr["sha256"], "octets": zr["octets"],
            "n_runs": 5, "graines": graines_att_zip,
        }
        for k, v in checks.items():
            if rec.get(k) != v:
                problemes.append(f"{zr['artefact']} registre {k}={rec.get(k)} != réel {v}")
        if zr["n_masters"] != 5 or zr["graines"] != graines_att_zip:
            problemes.append(f"{zr['artefact']} contenu n={zr['n_masters']} graines={zr['graines']} != {graines_att_zip}")
    ancres_att = []
    for r_i, ctrl in enumerate(CONTROLES):
        ancres_att.append(f"results_fast_v62_8129_r{r_i}_gdc_organoid_rot_{ctrl}")
        ancres_att += [f"results_fast_v62_8129_r{r_i}_gdc_organoid_rot_{ctrl}_nul_s{s}"
                       for s in range(28001 + 200 * r_i, 28006 + 200 * r_i)]
    ancres = sorted(e["dir"] for e in entries if e["venue"] == "local")
    if ancres != sorted(ancres_att):
        problemes.append(f"ancres locales={ancres} != attendues {sorted(ancres_att)}")
    for e in entries:
        if e["venue"] != "local": continue
        try:
            doc0 = json.load(open(e["master_path"]))
            mets0 = master_metrics(doc0)
            assert all(k in mets0 for k in METRIC_MAP.values())
        except Exception as ex:
            problemes.append(f"ancre {e['dir']} master_results.json invalide : {ex!r}")
    inventaire = {
        "zips_github": {"n": len(zip_records), "attendus": 390,
                        "par_dossier": dict(par_dossier),
                        "noms_uniques": len(set(noms_art)),
                        "manquants": sorted(attendu_art - set(noms_art)),
                        "en_trop": sorted(set(noms_art) - attendu_art),
                        "doublons": dups_art,
                        "registre": "artefacts_8129_sha.json",
                        "registre_sha256": sha256_file(reg_path),
                        "sha_compares": artefact_cross["compares"],
                        "sha_ecarts": artefact_cross["ecarts"],
                        "runs_par_zip": 5, "runs_github": n_github,
                        "octets_zips_total": sum(zr["octets"] for zr in zip_records)},
        "ancres_locales": {"n": len(ancres), "attendus": 60, "dossiers": ancres,
                           "reels": 10, "nuls_ancres": 50,
                           "master_results_json_valides": len(ancres)},
        "graines": {"n": len(graines), "min": graines[0], "max": graines[-1],
                    "attendues": "28001-30000", "manquantes": graines_manquantes,
                    "doublons": graines_doublons},
        "total_runs": len(entries), "problemes": problemes,
    }
    print(f"[8129] inventaire strict : zips={len(zip_records)}/390 dossiers={dict(par_dossier)} "
          f"ancres={len(ancres)}/60 problèmes={problemes}", flush=True)
    if problemes or artefact_cross["ecarts"] or artefact_cross["compares"] != 390:
        print("ARRÊT §8129 : écart d'inventaire, aucune archive écrite."); sys.exit(2)

    # --- écriture des parties (dossier temporaire puis renommage) ---
    out_dir = os.path.join(BASE, f"archive_{SEC}")
    tmp_dir = os.path.join(BASE, f"archive_{SEC}.tmp_build")
    if os.path.exists(out_dir):
        print(f"ARRÊT : {out_dir} existe déjà, rien écrasé."); sys.exit(3)
    os.makedirs(tmp_dir, exist_ok=False)

    entries.sort(key=sort_key)
    zip_cache = {}
    def github_gz(e):
        if e["zip_path"] not in zip_cache: zip_cache[e["zip_path"]] = zipfile.ZipFile(e["zip_path"])
        return zip_cache[e["zip_path"]].read(e["zip_entry"])

    parts = []
    runs_report = []
    score_mismatches = []
    metadata_warnings = []

    part_idx = 0
    tar = None; raw_f = None; gz_f = None; cur_est = 0; cur_runs = []
    def open_part():
        nonlocal part_idx, tar, raw_f, gz_f, cur_est, cur_runs
        part_idx += 1
        fname = f"archive_{SEC}_part{part_idx:02d}.tar.gz"
        raw_f = open(os.path.join(tmp_dir, fname), "wb")
        gz_f = gzip.GzipFile(filename="", mode="wb", compresslevel=OUTER_GZIP_LEVEL, mtime=0, fileobj=raw_f)
        tar = tarfile.open(fileobj=gz_f, mode="w|", format=tarfile.PAX_FORMAT)
        cur_est = 0; cur_runs = []
        return fname
    def close_part():
        nonlocal tar, gz_f, raw_f
        tar.close(); gz_f.close(); raw_f.close()
        parts.append({"file": f"archive_{SEC}_part{part_idx:02d}.tar.gz", "runs": list(cur_runs)})
    cur_fname = open_part()

    for i, e in enumerate(entries):
        x = expected[e["run_id"]]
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
        bad = []
        for ek, mk in METRIC_MAP.items():
            if float(mets[mk]) != float(x["metrics"][ek]):
                bad.append({"champ": ek, "master": mets[mk], "extraction": x["metrics"][ek]})
        if bad:
            score_mismatches.append({"run_id": e["run_id"], "champs": bad})
        md = doc.get("metadata", {})
        if md.get("control") != x["controle"] or md.get("target") != x["cible"]:
            metadata_warnings.append({"run_id": e["run_id"], "control": md.get("control"),
                                      "target": md.get("target"), "attendu": [x["controle"], x["cible"]]})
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
            print(f"[{SEC}] {i+1}/{len(entries)} runs archivés, partie {part_idx}", flush=True)
    close_part()
    for zf in zip_cache.values(): zf.close()

    for p in parts:
        fp = os.path.join(tmp_dir, p["file"])
        p["octets"] = os.path.getsize(fp); p["sha256"] = sha256_file(fp); p["n_runs"] = len(p["runs"])
        if p["octets"] > CAP_BYTES:
            print(f"ARRÊT : {p['file']} = {p['octets']} octets > plafond {CAP_BYTES}"); sys.exit(4)
    print(f"[{SEC}] parties={len(parts)} tailles={[p['octets'] for p in parts]}", flush=True)

    sums_path = os.path.join(tmp_dir, "SHA256SUMS.txt")
    with open(sums_path, "w", encoding="utf-8") as f:
        for p in parts: f.write(f"{p['sha256']}  {p['file']}\n")
    sums_sha = sha256_file(sums_path)

    # --- vérification : réouverture des parties, membres + SHA internes ---
    expected_members = {r["chemin_interne"]: r for r in runs_report}
    seen_members = Counter(); inner_sha_bad = []
    archive_score_mismatches = []; archive_runs_compares = 0
    for p in parts:
        with tarfile.open(os.path.join(tmp_dir, p["file"]), "r:gz") as tf:
            for m in tf:
                if not m.isfile(): continue
                seen_members[m.name] += 1
                data = tf.extractfile(m).read()
                exp_r = expected_members.get(m.name)
                if exp_r is None or sha256_bytes(data) != exp_r["gz_sha256"]:
                    inner_sha_bad.append(m.name); continue
                x = expected[exp_r["run_id"]]
                mets_a = master_metrics(json.loads(gzip.decompress(data)))
                archive_runs_compares += 1
                bad_a = [{"champ": ek, "archive": mets_a[mk], "extraction": x["metrics"][ek]}
                         for ek, mk in METRIC_MAP.items()
                         if float(mets_a[mk]) != float(x["metrics"][ek])]
                if bad_a:
                    archive_score_mismatches.append({"run_id": exp_r["run_id"],
                                                     "graine": exp_r["graine"], "champs": bad_a})
    member_missing = sorted(set(expected_members) - set(seen_members))
    member_dups = sorted(k for k, v in seen_members.items() if v > 1)
    print(f"[{SEC}] réouverture : membres={sum(seen_members.values())} manquants={len(member_missing)} "
          f"doublons={len(member_dups)} sha_internes_ecarts={len(inner_sha_bad)} "
          f"runs_archive_compares={archive_runs_compares} ecarts_scores_archive={len(archive_score_mismatches)}",
          flush=True)
    if member_missing or member_dups or inner_sha_bad or archive_score_mismatches \
       or score_mismatches or sum(seen_members.values()) != 2010:
        print(f"ARRÊT §{SEC} : écart de vérification, dossier temporaire conservé tel quel : {tmp_dir}")
        sys.exit(5)

    os.rename(tmp_dir, out_dir)

    proc = subprocess.run(["sha256sum", "-c", "SHA256SUMS.txt"], cwd=out_dir,
                          capture_output=True, text=True)
    sha256sum_c = {"commande": f"cd archive_{SEC} && sha256sum -c SHA256SUMS.txt",
                   "code_retour": proc.returncode,
                   "sortie": proc.stdout.strip().splitlines(),
                   "erreur": proc.stderr.strip(),
                   "verdict": "OK" if proc.returncode == 0 else "ÉCHEC"}
    print(f"[{SEC}] sha256sum -c : code={proc.returncode} sortie={sha256sum_c['sortie']}", flush=True)

    # copie du SHA256SUMS à côté du rapport, comme archive_8127_SHA256SUMS.txt
    with open(os.path.join(BASE, f"archive_{SEC}_SHA256SUMS.txt"), "w", encoding="utf-8") as f:
        for p in parts: f.write(f"{p['sha256']}  {p['file']}\n")

    now = datetime.now(ZoneInfo("America/Toronto"))
    ecarts = []
    ecarts.append("extraction_8129.json porte l'artefact de chaque nul GitHub mais pas de champ "
                  "run_github : run_github=51043557171 repris de section_8.129_gdc_profondeur.md "
                  "(succès 391/391). Aucun écart de run.")
    if tronque:
        ecarts.append(f"dossiers TRONQUE exclus de l'archive : {tronque}.")
    report = {
        "archive": f"archive_{SEC}", "section": "§8.129",
        "construite_le": now.isoformat(),
        "constructeur": {"script": "build_archive_8129.py",
                         "script_sha256": sha256_file(os.path.join(BASE, "build_archive_8129.py")),
                         "modele": "build_archive_8127.py (§8.127), même mécanique",
                         "methode": "stream depuis les zips GitHub (master_results.json.gz tel quel) et les "
                                    "dossiers locaux (master_results.json gzippé niveau 9, mtime=0) ; "
                                    "parties tar.gz reproductibles (tar mtime=0 uid/gid=0, gzip externe "
                                    "niveau 6 mtime=0), plafond 110 Mio/partie ; aucun original supprimé"},
        "sources": {
            "extraction": {"fichier": "extraction_8129.json", "sha256": sha256_file(ext_path),
                           "protocole_sha256": ext.get("protocole_sha256"),
                           "run_github": ext.get("run_github", RUN_GITHUB), "n_scores": ext.get("n_scores"),
                           "venues": ext.get("venues")},
            "zips_github": zip_records,
            "croisement_registres_artefacts_sha": artefact_cross,
            "inventaire": inventaire,
            "dossiers_locaux_exclus_tronque": tronque,
        },
        "comptes": {"attendus_fusion": len(expected), "attendus_concordance": 0,
                    "github": n_github, "locaux": n_local, "concordance_locaux": 0,
                    "total_archive": len(entries),
                    "par_rotation": dict(Counter(e["rotation"] for e in entries))},
        "reconciliation": {
            "identite": {"manquants": missing, "en_trop": extra, "doublons": dups,
                         "venue_mismatch": venue_mismatch, "artefact_mismatch": artefact_mismatch,
                         "verdict": "chaque run de l'extraction présent exactement une fois"},
            "graines": {"attendues": "28001-30000", "n": len(graines),
                        "min": graines[0], "max": graines[-1],
                        "manquantes": graines_manquantes, "doublons": graines_doublons,
                        "verdict": "couverture exacte 28001-30000, aucun doublon ni manquant"},
            "scores_fusion": {"champs_compares": list(METRIC_MAP), "n_runs_compares": len(expected),
                              "n_ecarts": len(score_mismatches), "ecarts": score_mismatches,
                              "methode": "best_config.metrics du master vs extraction, égalité flottante exacte"},
            "scores_archive": {"champs_compares": list(METRIC_MAP),
                               "n_runs_compares": archive_runs_compares,
                               "n_ecarts": len(archive_score_mismatches),
                               "ecarts": archive_score_mismatches,
                               "methode": "réouverture des parties, membre décompressé, "
                                          "best_config.metrics vs extraction, égalité flottante exacte"},
            "metadonnees_controle_cible": {"n_avertissements": len(metadata_warnings),
                                           "avertissements": metadata_warnings},
            "concordance_r1b7": None,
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
            "sha256sum_c": sha256sum_c,
        },
        "ecarts_nommes": ecarts,
        "duree_construction_s": round(time.time() - t_start, 1),
        "runs": runs_report,
    }
    rep_path = os.path.join(BASE, f"archive_{SEC}_report.json")
    with open(rep_path, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=1)
    print(f"[{SEC}] rapport écrit : {rep_path} sha256={sha256_file(rep_path)}", flush=True)
    print(f"[{SEC}] scores fusion écarts={len(score_mismatches)} avertissements métadonnées={len(metadata_warnings)}",
          flush=True)
    print(f"[{SEC}] TERMINÉ en {round(time.time()-t_start,1)} s", flush=True)

if __name__ == "__main__":
    main()
