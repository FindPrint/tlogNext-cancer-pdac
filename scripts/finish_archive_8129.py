#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Reprise cadencée de l'archive checkpoints PDAC §8.129 après blocage quota
par rafales (Errno 122 pendant la partie 07 de build_archive_8129.py).
- Réutilise les parties 01-06 fermées de archive_8129.tmp_build/ après
  vérification : gzip -t OK (avant lancement), membres tar exactement égaux
  dans l'ordre à la partition déterministe du script d'origine, puis SHA
  internes et métriques revérifiés par réouverture complète des 7 parties.
- Supprime uniquement la partie 07 tronquée (produit de la tentative
  bloquée, pas une source de campagne) et la réécrit seule en cadencé :
  chunks 256 Kio + pause 0,08 s (~3,3 Mio/s max), flush+fsync+pause 2 s
  tous les 8 Mio, pause 30 s avant, fsync final + pause 25 s.
  Errno 122 : pause 60 s et reprise, 3 tentatives max.
- Même mécanique tar/gzip que build_archive_8129.py, plafond 110 Mio/partie.
  Aucun original supprimé ni modifié, aucun push, aucune Release.
"""
import os, re, sys, json, gzip, hashlib, zipfile, tarfile, io, time, subprocess, errno
from datetime import datetime
from zoneinfo import ZoneInfo
from collections import Counter
sys.path.insert(0, "/home/hatch/workspace/runs/pdac-v6")
import build_archive_8129 as B
BASE, SEC = B.BASE, B.SEC
TMP_DIR = os.path.join(BASE, f"archive_{SEC}.tmp_build")
OUT_DIR = os.path.join(BASE, f"archive_{SEC}")
CHUNK, CHUNK_SLEEP = 256 * 1024, 0.08
FSYNC_EVERY, FSYNC_SLEEP = 8 * 1024 * 1024, 2.0

class ThrottledWriter:
    def __init__(self, raw):
        self.raw, self.written, self.since_fsync = raw, 0, 0
    def write(self, data):
        view, total = memoryview(data), 0
        while total < len(view):
            n = self.raw.write(view[total:total + CHUNK])
            total += n; self.written += n; self.since_fsync += n
            time.sleep(CHUNK_SLEEP)
            if self.since_fsync >= FSYNC_EVERY:
                self.raw.flush(); os.fsync(self.raw.fileno())
                self.since_fsync = 0; time.sleep(FSYNC_SLEEP)
        return total
    def flush(self): self.raw.flush()
    def close(self):
        self.raw.flush(); os.fsync(self.raw.fileno()); self.raw.close()

def write_part_cadenced(part_entries, gz_by_run, dest_path):
    raw = open(dest_path, "wb"); writer = ThrottledWriter(raw)
    gz_f = gzip.GzipFile(filename="", mode="wb",
                         compresslevel=B.OUTER_GZIP_LEVEL, mtime=0, fileobj=writer)
    tar = tarfile.open(fileobj=gz_f, mode="w|", format=tarfile.PAX_FORMAT)
    try:
        for e in part_entries:
            gz_bytes = gz_by_run[e["run_id"]]
            ti = tarfile.TarInfo(name=e["internal_path"])
            ti.size = len(gz_bytes); ti.mtime = 0; ti.mode = 0o644
            ti.uid = 0; ti.gid = 0; ti.uname = ""; ti.gname = ""
            tar.addfile(ti, io.BytesIO(gz_bytes))
        tar.close(); gz_f.close()
    finally:
        if not raw.closed: writer.close()
    return writer.written

def main():
    t_start = time.time()
    if os.path.exists(OUT_DIR):
        print(f"ARRÊT : {OUT_DIR} existe déjà."); sys.exit(3)
    for p in (os.path.join(BASE, f"archive_{SEC}_report.json"),
              os.path.join(BASE, f"archive_{SEC}_SHA256SUMS.txt")):
        if os.path.exists(p):
            print(f"ARRÊT : {p} existe déjà."); sys.exit(3)
    if not os.path.isdir(TMP_DIR):
        print(f"ARRÊT : {TMP_DIR} absent."); sys.exit(3)
    ext_path = os.path.join(BASE, "extraction_8129.json")
    ext = json.load(open(ext_path))
    expected = B.build_expected(ext)
    entries, zip_records, tronque = B.build_actual()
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
    print(f"[{SEC}] attendus={len(expected)} github={n_github} local={n_local} "
          f"total={len(entries)} graines={len(graines)} "
          f"manquantes={graines_manquantes} doublons={graines_doublons}", flush=True)
    print(f"[{SEC}] manquants={missing} en_trop={extra} doublons={dups} "
          f"venue_mismatch={venue_mismatch} artefact_mismatch={artefact_mismatch}", flush=True)
    if missing or extra or dups or venue_mismatch or artefact_mismatch or graines != graines_att:
        print("ARRÊT : écart d'identité, rien écrit."); sys.exit(2)
    if n_github != 1950 or n_local != 60 or len(expected) != 2010:
        print("ARRÊT : comptes inattendus."); sys.exit(2)
    zip_sha = {}
    for zr in zip_records:
        zr["sha256"] = B.sha256_file(zr["path"]); zr["octets"] = os.path.getsize(zr["path"])
        zip_sha[zr["artefact"]] = zr["sha256"]
    reg_path = os.path.join(BASE, "artefacts_8129_sha.json")
    reg = json.load(open(reg_path))
    artefact_cross = {"compares": 0, "ecarts": []}
    zip_sha_by_file = {os.path.basename(zr["path"]): zr["sha256"] for zr in zip_records}
    for art, rec in reg.get("artefacts", {}).items():
        ref = rec.get("sha256"); base = rec.get("fichier_telecharge")
        ours = zip_sha_by_file.get(base) if base else zip_sha.get(art)
        if ours and ref:
            artefact_cross["compares"] += 1
            if ours != ref:
                artefact_cross["ecarts"].append({"artefact": art, "fichier": base,
                                                  "zip_sha256": ours, "registre_sha256": ref})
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
        problemes.append("registre : ensemble != 390 attendus")
    if reg.get("n_artefacts") != 390 or reg.get("n_runs_total") != 1950 \
       or reg.get("graines_manquantes") not in (0, []) or reg.get("graines_en_doublon") not in (0, []):
        problemes.append("registre en-tête inattendu")
    par_dossier = Counter(os.path.basename(os.path.dirname(zr["path"])) for zr in zip_records)
    if dict(par_dossier) != B.SESS_ATTENDUS:
        problemes.append(f"répartition dossiers={dict(par_dossier)} != {B.SESS_ATTENDUS}")
    for zr in zip_records:
        rec = reg["artefacts"].get(zr["artefact"], {})
        m = re.match(r"nulls-8129-r(\d+)-b(\d+)$", zr["artefact"])
        r_i, b_i = int(m.group(1)), int(m.group(2))
        base_graine = 28006 + 200 * r_i + 5 * b_i
        graines_att_zip = list(range(base_graine, base_graine + 5))
        checks = {"fichier_telecharge": os.path.basename(zr["path"]),
                  "dossier": os.path.basename(os.path.dirname(zr["path"])),
                  "sha256": zr["sha256"], "octets": zr["octets"],
                  "n_runs": 5, "graines": graines_att_zip}
        for k, v in checks.items():
            if rec.get(k) != v:
                problemes.append(f"{zr['artefact']} registre {k}={rec.get(k)} != réel {v}")
        if zr["n_masters"] != 5 or zr["graines"] != graines_att_zip:
            problemes.append(f"{zr['artefact']} contenu n={zr['n_masters']} graines={zr['graines']}")
    ancres_att = []
    for r_i, ctrl in enumerate(B.CONTROLES):
        ancres_att.append(f"results_fast_v62_8129_r{r_i}_gdc_organoid_rot_{ctrl}")
        ancres_att += [f"results_fast_v62_8129_r{r_i}_gdc_organoid_rot_{ctrl}_nul_s{s}"
                       for s in range(28001 + 200 * r_i, 28006 + 200 * r_i)]
    ancres = sorted(e["dir"] for e in entries if e["venue"] == "local")
    if ancres != sorted(ancres_att): problemes.append("ancres locales != attendues")
    for e in entries:
        if e["venue"] != "local": continue
        try:
            mets0 = B.master_metrics(json.load(open(e["master_path"])))
            assert all(k in mets0 for k in B.METRIC_MAP.values())
        except Exception as ex:
            problemes.append(f"ancre {e['dir']} invalide : {ex!r}")
    inventaire = {
        "zips_github": {"n": len(zip_records), "attendus": 390,
                        "par_dossier": dict(par_dossier),
                        "noms_uniques": len(set(noms_art)),
                        "manquants": sorted(attendu_art - set(noms_art)),
                        "en_trop": sorted(set(noms_art) - attendu_art),
                        "doublons": dups_art, "registre": "artefacts_8129_sha.json",
                        "registre_sha256": B.sha256_file(reg_path),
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
        "total_runs": len(entries), "problemes": problemes}
    print(f"[8129] inventaire strict : zips={len(zip_records)}/390 "
          f"dossiers={dict(par_dossier)} ancres={len(ancres)}/60 problèmes={problemes}", flush=True)
    if problemes or artefact_cross["ecarts"] or artefact_cross["compares"] != 390:
        print("ARRÊT : écart d'inventaire, rien écrit."); sys.exit(2)
    entries.sort(key=B.sort_key)
    zip_cache = {}
    def github_gz(e):
        if e["zip_path"] not in zip_cache:
            zip_cache[e["zip_path"]] = zipfile.ZipFile(e["zip_path"])
        return zip_cache[e["zip_path"]].read(e["zip_entry"])
    gz_len = {}
    for e in entries:
        gz_len[e["run_id"]] = e["gz_size_hint"] if e["kind"] == "github" else \
            len(B.gzip_det(open(e["master_path"], "rb").read()))
    partition, cur, cur_est = [], [], 0
    for e in entries:
        est = gz_len[e["run_id"]] + 1024
        if cur and cur_est + est > B.CAP_EST:
            partition.append(cur); cur, cur_est = [], 0
        cur.append(e); cur_est += est
    if cur: partition.append(cur)
    print(f"[8129] partition : {len(partition)} parties, "
          f"comptes={[len(p) for p in partition]}", flush=True)
    if len(partition) != 7:
        print("ARRÊT : partition != 7 parties."); sys.exit(2)
    part_of = {}
    for idx, part in enumerate(partition, 1):
        for e in part:
            part_of[e["run_id"]] = f"archive_{SEC}_part{idx:02d}.tar.gz"
    reuse_info = []
    for idx in range(1, 7):
        fname = f"archive_{SEC}_part{idx:02d}.tar.gz"
        fpath = os.path.join(TMP_DIR, fname)
        if not os.path.isfile(fpath):
            print(f"ARRÊT : {fname} absente."); sys.exit(3)
        with tarfile.open(fpath, "r:gz") as tf:
            names = [m.name for m in tf if m.isfile()]
        ok = names == [e["internal_path"] for e in partition[idx - 1]]
        reuse_info.append({"file": fname, "octets_avant_reprise": os.path.getsize(fpath),
                           "membres": len(names), "membres_conformes_partition": ok})
        print(f"[8129] réutilisation {fname} : {len(names)} membres, conforme={ok}", flush=True)
        if not ok:
            print("ARRÊT : partie existante non conforme."); sys.exit(3)
    runs_report, score_mismatches, metadata_warnings, gz_part07 = [], [], [], {}
    for i, e in enumerate(entries):
        x = expected[e["run_id"]]
        if e["kind"] == "github":
            gz_bytes = github_gz(e); json_bytes = gzip.decompress(gz_bytes)
            src_ref = f"{e['zip_path']}::{e['zip_entry']}"; src_json_sha = None
        else:
            json_bytes = open(e["master_path"], "rb").read()
            src_json_sha = B.sha256_bytes(json_bytes)
            gz_bytes = B.gzip_det(json_bytes); src_ref = e["master_path"]
        if len(gz_bytes) != gz_len[e["run_id"]]:
            print(f"ARRÊT : longueur gz incohérente {e['run_id']}"); sys.exit(2)
        doc = json.loads(json_bytes); mets = B.master_metrics(doc)
        bad = [{"champ": ek, "master": mets[mk], "extraction": x["metrics"][ek]}
               for ek, mk in B.METRIC_MAP.items()
               if float(mets[mk]) != float(x["metrics"][ek])]
        if bad: score_mismatches.append({"run_id": e["run_id"], "champs": bad})
        md = doc.get("metadata", {})
        if md.get("control") != x["controle"] or md.get("target") != x["cible"]:
            metadata_warnings.append({"run_id": e["run_id"], "control": md.get("control"),
                                      "target": md.get("target"),
                                      "attendu": [x["controle"], x["cible"]]})
        if part_of[e["run_id"]] == f"archive_{SEC}_part07.tar.gz":
            gz_part07[e["run_id"]] = gz_bytes
        runs_report.append({
            "run_id": e["run_id"], "rotation": e["rotation"], "graine": e["seed"],
            "venue": e["venue"], "artefact": e["artefact"],
            "chemin_interne": e["internal_path"], "partie": part_of[e["run_id"]],
            "source": src_ref, "gz_sha256": B.sha256_bytes(gz_bytes),
            "gz_octets": len(gz_bytes), "json_sha256": B.sha256_bytes(json_bytes),
            "json_octets": len(json_bytes), "json_source_sha256": src_json_sha,
            "maxsep": mets["max_separation"]})
        if (i + 1) % 500 == 0:
            print(f"[8129] {i+1}/{len(entries)} runs relus et comparés", flush=True)
    for zf in zip_cache.values(): zf.close()
    print(f"[8129] scores fusion écarts={len(score_mismatches)} "
          f"avertissements métadonnées={len(metadata_warnings)}", flush=True)
    if score_mismatches:
        print("ARRÊT : écarts de scores avant écriture."); sys.exit(2)
    part07_path = os.path.join(TMP_DIR, f"archive_{SEC}_part07.tar.gz")
    truncated_size = os.path.getsize(part07_path) if os.path.exists(part07_path) else None
    attempts = []
    print("[8129] pause 30 s avant écriture cadencée partie 07", flush=True)
    time.sleep(30)
    for attempt in range(1, 4):
        if os.path.exists(part07_path):
            os.remove(part07_path)
        t_att = time.time()
        try:
            written = write_part_cadenced(partition[6], gz_part07, part07_path)
        except OSError as ex:
            attempts.append({"tentative": attempt, "errno": ex.errno, "erreur": repr(ex),
                             "octets_partiels": os.path.getsize(part07_path)
                             if os.path.exists(part07_path) else 0,
                             "duree_s": round(time.time() - t_att, 1)})
            print(f"[8129] tentative {attempt} ÉCHEC errno={ex.errno} : {ex!r}", flush=True)
            if ex.errno == errno.EDQUOT and attempt < 3:
                print("[8129] Errno 122 : pause 60 s avant reprise", flush=True)
                time.sleep(60); continue
            print("ARRÊT : partie 07 impossible, tmp_build conservé."); sys.exit(6)
        attempts.append({"tentative": attempt, "errno": None, "octets_ecrits": written,
                         "duree_s": round(time.time() - t_att, 1)})
        print(f"[8129] partie 07 écrite cadencé : {written} octets "
              f"en {round(time.time()-t_att,1)} s (tentative {attempt})", flush=True)
        break
    print("[8129] pause 25 s après partie 07", flush=True)
    time.sleep(25)
    parts = []
    for idx, part in enumerate(partition, 1):
        fname = f"archive_{SEC}_part{idx:02d}.tar.gz"
        fp = os.path.join(TMP_DIR, fname)
        parts.append({"file": fname, "runs": [e["run_id"] for e in part],
                      "octets": os.path.getsize(fp), "sha256": B.sha256_file(fp),
                      "n_runs": len(part)})
        if parts[-1]["octets"] > B.CAP_BYTES:
            print(f"ARRÊT : {fname} > plafond {B.CAP_BYTES}"); sys.exit(4)
    print(f"[8129] parties={len(parts)} tailles={[p['octets'] for p in parts]}", flush=True)
    sums_path = os.path.join(TMP_DIR, "SHA256SUMS.txt")
    with open(sums_path, "w", encoding="utf-8") as f:
        for p in parts: f.write(f"{p['sha256']}  {p['file']}\n")
        f.flush(); os.fsync(f.fileno())
    sums_sha = B.sha256_file(sums_path)
    time.sleep(5)
    expected_members = {r["chemin_interne"]: r for r in runs_report}
    seen_members, inner_sha_bad = Counter(), []
    archive_score_mismatches, archive_runs_compares = [], 0
    for p in parts:
        with tarfile.open(os.path.join(TMP_DIR, p["file"]), "r:gz") as tf:
            for m in tf:
                if not m.isfile(): continue
                seen_members[m.name] += 1
                data = tf.extractfile(m).read()
                exp_r = expected_members.get(m.name)
                if exp_r is None or B.sha256_bytes(data) != exp_r["gz_sha256"]:
                    inner_sha_bad.append(m.name); continue
                x = expected[exp_r["run_id"]]
                mets_a = B.master_metrics(json.loads(gzip.decompress(data)))
                archive_runs_compares += 1
                bad_a = [{"champ": ek, "archive": mets_a[mk], "extraction": x["metrics"][ek]}
                         for ek, mk in B.METRIC_MAP.items()
                         if float(mets_a[mk]) != float(x["metrics"][ek])]
                if bad_a:
                    archive_score_mismatches.append({"run_id": exp_r["run_id"],
                                                     "graine": exp_r["graine"],
                                                     "champs": bad_a})
    member_missing = sorted(set(expected_members) - set(seen_members))
    member_dups = sorted(k for k, v in seen_members.items() if v > 1)
    print(f"[8129] réouverture : membres={sum(seen_members.values())} "
          f"manquants={len(member_missing)} doublons={len(member_dups)} "
          f"sha_internes_ecarts={len(inner_sha_bad)} "
          f"runs_archive_compares={archive_runs_compares} "
          f"ecarts_scores_archive={len(archive_score_mismatches)}", flush=True)
    if member_missing or member_dups or inner_sha_bad or archive_score_mismatches \
       or score_mismatches or sum(seen_members.values()) != 2010:
        print(f"ARRÊT : écart de vérification, tmp_build conservé : {TMP_DIR}"); sys.exit(5)
    os.rename(TMP_DIR, OUT_DIR)
    proc = subprocess.run(["sha256sum", "-c", "SHA256SUMS.txt"], cwd=OUT_DIR,
                          capture_output=True, text=True)
    sha256sum_c = {"commande": f"cd archive_{SEC} && sha256sum -c SHA256SUMS.txt",
                   "code_retour": proc.returncode,
                   "sortie": proc.stdout.strip().splitlines(),
                   "erreur": proc.stderr.strip(),
                   "verdict": "OK" if proc.returncode == 0 else "ÉCHEC"}
    print(f"[8129] sha256sum -c : code={proc.returncode} {sha256sum_c['sortie']}", flush=True)
    if proc.returncode != 0:
        print("ARRÊT : sha256sum -c en échec."); sys.exit(5)
    with open(os.path.join(BASE, f"archive_{SEC}_SHA256SUMS.txt"), "w", encoding="utf-8") as f:
        for p in parts: f.write(f"{p['sha256']}  {p['file']}\n")
        f.flush(); os.fsync(f.fileno())
    now = datetime.now(ZoneInfo("America/Toronto"))
    ecarts = [
        "extraction_8129.json porte l'artefact de chaque nul GitHub mais pas de champ "
        "run_github : run_github=51043557171 repris de section_8.129_gdc_profondeur.md "
        "(succès 391/391). Aucun écart de run.",
        "Reprise après blocage quota par rafales (Errno 122 pendant la partie 07 de "
        "build_archive_8129.py) : parties 01-06 réutilisées après vérification "
        "(gzip -t OK, membres conformes à la partition déterministe, SHA internes et "
        "métriques revérifiés par réouverture) ; partie 07 tronquée supprimée puis "
        "réécrite seule en écriture cadencée par finish_archive_8129.py. "
        "Aucun fichier de campagne supprimé."]
    if tronque:
        ecarts.append(f"dossiers TRONQUE exclus de l'archive : {tronque}.")
    report = {
        "archive": f"archive_{SEC}", "section": "§8.129",
        "construite_le": now.isoformat(),
        "constructeur": {
            "script": "finish_archive_8129.py (reprise cadencée)",
            "script_sha256": B.sha256_file(os.path.join(BASE, "finish_archive_8129.py")),
            "script_origine": "build_archive_8129.py",
            "script_origine_sha256": B.sha256_file(os.path.join(BASE, "build_archive_8129.py")),
            "modele": "build_archive_8127.py (§8.127), même mécanique",
            "methode": "parties 01-06 de la tentative bloquée par quota (Errno 122) "
                       "réutilisées après vérification complète ; partie 07 réécrite seule "
                       "en cadencé (chunks 256 Kio, pause 0,08 s, fsync tous les 8 Mio "
                       "+ pause 2 s, pause 30 s avant, 25 s après) ; stream depuis les "
                       "zips GitHub (master_results.json.gz tel quel) et les dossiers "
                       "locaux (master_results.json gzippé niveau 9, mtime=0) ; parties "
                       "tar.gz reproductibles (tar mtime=0 uid/gid=0, gzip externe "
                       "niveau 6 mtime=0), plafond 110 Mio/partie ; aucun original supprimé",
            "reprise": {"parties_reutilisees": reuse_info,
                        "partie07_tronquee_octets_supprimes": truncated_size,
                        "tentatives_partie07": attempts,
                        "cadence": {"chunk_octets": CHUNK, "pause_chunk_s": CHUNK_SLEEP,
                                    "fsync_tous_les_octets": FSYNC_EVERY,
                                    "pause_fsync_s": FSYNC_SLEEP,
                                    "pause_avant_s": 30, "pause_apres_s": 25}}},
        "sources": {
            "extraction": {"fichier": "extraction_8129.json", "sha256": B.sha256_file(ext_path),
                           "protocole_sha256": ext.get("protocole_sha256"),
                           "run_github": ext.get("run_github", B.RUN_GITHUB),
                           "n_scores": ext.get("n_scores"), "venues": ext.get("venues")},
            "zips_github": zip_records,
            "croisement_registres_artefacts_sha": artefact_cross,
            "inventaire": inventaire,
            "dossiers_locaux_exclus_tronque": tronque},
        "comptes": {"attendus_fusion": len(expected), "attendus_concordance": 0,
                    "github": n_github, "locaux": n_local, "concordance_locaux": 0,
                    "total_archive": len(entries),
                    "par_rotation": dict(Counter(e["rotation"] for e in entries))},
        "reconciliation": {
            "identite": {"manquants": missing, "en_trop": extra, "doublons": dups,
                         "venue_mismatch": venue_mismatch,
                         "artefact_mismatch": artefact_mismatch,
                         "verdict": "chaque run de l'extraction présent exactement une fois"},
            "graines": {"attendues": "28001-30000", "n": len(graines),
                        "min": graines[0], "max": graines[-1],
                        "manquantes": graines_manquantes, "doublons": graines_doublons,
                        "verdict": "couverture exacte 28001-30000, aucun doublon ni manquant"},
            "scores_fusion": {"champs_compares": list(B.METRIC_MAP),
                              "n_runs_compares": len(expected),
                              "n_ecarts": len(score_mismatches), "ecarts": score_mismatches,
                              "methode": "best_config.metrics du master vs extraction, "
                                         "égalité flottante exacte"},
            "scores_archive": {"champs_compares": list(B.METRIC_MAP),
                               "n_runs_compares": archive_runs_compares,
                               "n_ecarts": len(archive_score_mismatches),
                               "ecarts": archive_score_mismatches,
                               "methode": "réouverture des parties, membre décompressé, "
                                          "best_config.metrics vs extraction, "
                                          "égalité flottante exacte"},
            "metadonnees_controle_cible": {"n_avertissements": len(metadata_warnings),
                                           "avertissements": metadata_warnings},
            "concordance_r1b7": None},
        "parties": parts,
        "sha256sums_txt_sha256": sums_sha,
        "totaux": {"n_parties": len(parts),
                   "octets_parties": sum(p["octets"] for p in parts),
                   "octets_gz_internes": sum(r["gz_octets"] for r in runs_report),
                   "octets_json_decompresses": sum(r["json_octets"] for r in runs_report)},
        "verification": {
            "plafond_110_mio": all(p["octets"] <= B.CAP_BYTES for p in parts),
            "reouverture_parties": {"membres_lus": sum(seen_members.values()),
                                    "membres_manquants": member_missing,
                                    "membres_en_doublon": member_dups,
                                    "sha256_internes_ecarts": inner_sha_bad},
            "sha256sum_c": sha256sum_c},
        "ecarts_nommes": ecarts,
        "duree_construction_s": round(time.time() - t_start, 1),
        "runs": runs_report}
    rep_path = os.path.join(BASE, f"archive_{SEC}_report.json")
    payload = json.dumps(report, ensure_ascii=False, indent=1).encode("utf-8")
    with open(rep_path, "wb") as f:
        for i in range(0, len(payload), CHUNK):
            f.write(payload[i:i + CHUNK]); time.sleep(0.05)
        f.flush(); os.fsync(f.fileno())
    print(f"[8129] rapport écrit : {rep_path} sha256={B.sha256_file(rep_path)}", flush=True)
    print(f"[8129] TERMINÉ en {round(time.time()-t_start,1)} s", flush=True)

if __name__ == "__main__":
    main()
