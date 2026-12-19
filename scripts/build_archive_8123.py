#!/usr/bin/env python3
"""Archive des checkpoints §8.123 (CLDN18 + bras couple REG4, PDAC v6.2).

Construit les parties zip des 2 412 master_results.json :
  - 72 locaux : /home/hatch/workspace/runs/pdac-v6/results_fast_v62_8123_*/master_results.json
  - 2 340 GitHub : artefacts du run 50285632563 (master_results.json.gz décompressés)
Nom canonique dans l'archive : results_fast_v62_8123_r<R>_<paire>_rot_<ctrl>[_nul_sXXXXX]/master_results.json
Chaque partie : zip autonome + MANIFEST_SHA256.txt interne, vérifié écart 0.
Croisement scores : max_separation de chaque fichier == extraction_8123.json.
Reprenable : plan figé sur disque, parties vérifiées sautées au relancement.
Chemins absolus /home/hatch (contexte systemd-run).
Adaptation de build_archive_8123.py (§8.122), mécanique identique.
"""
import gzip
import hashlib
import io
import json
import os
import re
import sys
import time
import zipfile
from collections import Counter

BASE = "/home/hatch/workspace/runs/pdac-v6"
OUT = "/home/hatch/workspace/runs/pdac-v6/archive_8123"
EXTRACTION = os.path.join(BASE, "extraction_8123.json")
ARTEFACTS_SHA = os.path.join(BASE, "artefacts_8123_sha.json")
PLAN_PATH = os.path.join(OUT, "plan_8123.json")
LOG_PATH = os.path.join(OUT, "build.log")
MANIFEST_NAME = "MANIFEST_SHA256.txt"
EXPECTED_TOTAL = 2412
EST_CAP = 95 * 1024 * 1024          # plafond estimé par partie (plan)
HARD_CAP = 110 * 1024 * 1024        # plafond dur vérifié après écriture (< ~120 Mo)
FIXED_DT = (1980, 1, 1, 0, 0, 0)    # horodatage zip fixe (reproductibilité)
SCORE_PATH = ("run_pipeline", "threshold_metadata", "threshold_optimization",
              "best_config", "metrics", "max_separation")

LOCAL_PAT = re.compile(r"results_fast_v62_8123_r(\d+)_([a-z0-9_]+)_rot_([a-z0-9]+)(?:_nul_s(\d+))?/master_results\.json$")
GH_PAT = re.compile(r"results_fast_gha_8123_r(\d+)_nul_s(\d+)/master_results\.json\.gz$")


def log(msg):
    line = f"{time.strftime('%Y-%m-%dT%H:%M:%S%z')} {msg}"
    print(line, flush=True)
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def canon(rotation, paire, ctrl_lower, seed):
    d = f"results_fast_v62_8123_r{rotation}_{paire}_rot_{ctrl_lower}"
    if seed is not None:
        d += f"_nul_s{seed}"
    return f"{d}/master_results.json"


def deflate_size(data):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        zf.writestr("x/master_results.json", data)
    return buf.tell()


# ---------------------------------------------------------------- inventaire
def build_inventory():
    ext = json.load(open(EXTRACTION, encoding="utf-8"))
    art = json.load(open(ARTEFACTS_SHA, encoding="utf-8"))

    # 1) Vérifier les SHA des zip d'artefacts contre artefacts_8123_sha.json
    zip_sha_mismatch = []
    for name, info in sorted(art["artefacts"].items()):
        for p in info["fichiers"]:
            if not os.path.exists(p):
                zip_sha_mismatch.append(f"{name}: {p} absent")
            elif sha256_file(p) != info["sha256"] or os.path.getsize(p) != info["octets"]:
                zip_sha_mismatch.append(f"{name}: sha/taille discordant")
    if zip_sha_mismatch:
        raise SystemExit(f"ARRET artefacts: mismatches={zip_sha_mismatch}")
    log(f"artefacts: {art['n_fichiers_zip']} zip SHA vérifiés, {art['n_artefacts_uniques']} uniques, écart 0")

    # 2) Attendus depuis extraction_8123.json
    expected = {}  # arcname -> dict(rotation, paire, controle, seed|None, maxsep)
    rot_meta = {}  # rotation -> (paire, ctrl_lower)
    for rk in sorted(ext["rotations"], key=lambda x: int(x[1:])):
        rv = ext["rotations"][rk]
        r = rv["rotation"]
        paire, ctrl = rv["paire"], rv["controle"].lower()
        rot_meta[r] = (paire, ctrl)
        expected[canon(r, paire, ctrl, None)] = {
            "rotation": r, "paire": paire, "controle": rv["controle"],
            "seed": None, "maxsep": rv["reel"]["maxsep"]}
        for k, v in rv["nuls_maxsep"].items():
            seed = int(k[1:])
            expected[canon(r, paire, ctrl, seed)] = {
                "rotation": r, "paire": paire, "controle": rv["controle"],
                "seed": seed, "maxsep": v}
    if len(expected) != EXPECTED_TOTAL or ext.get("n_scores") != EXPECTED_TOTAL:
        raise SystemExit(f"ARRET extraction: attendus={len(expected)} n_scores={ext.get('n_scores')}")

    # 3) Sources locales
    sources = {}  # arcname -> source dict
    for d in sorted(os.listdir(BASE)):
        if not d.startswith("results_fast_v62_8123_"):
            continue
        p = os.path.join(BASE, d, "master_results.json")
        if not os.path.isfile(p):
            continue
        rel = f"{d}/master_results.json"
        m = LOCAL_PAT.match(rel)
        if not m:
            raise SystemExit(f"ARRET nom local inattendu: {rel}")
        r, paire, ctrl = int(m.group(1)), m.group(2), m.group(3)
        if rot_meta.get(r) != (paire, ctrl):
            raise SystemExit(f"ARRET local: rotation {r} paire/ctrl {paire}/{ctrl} != extraction {rot_meta.get(r)}")
        seed = int(m.group(4)) if m.group(4) else None
        arc = canon(r, paire, ctrl, seed)
        if arc in sources:
            raise SystemExit(f"ARRET doublon local: {arc}")
        sources[arc] = {"kind": "local", "path": p, "rel": rel}

    # 4) Sources GitHub (artefacts uniques, premier fichier de chaque artefact)
    gh_est = {}
    for name, info in sorted(art["artefacts"].items()):
        zpath = info["fichiers"][0]
        with zipfile.ZipFile(zpath) as zf:
            for zi in zf.infolist():
                m = GH_PAT.match(zi.filename)
                if not m:
                    raise SystemExit(f"ARRET entrée artefact inattendue: {name} {zi.filename}")
                r, seed = int(m.group(1)), int(m.group(2))
                if r not in rot_meta:
                    raise SystemExit(f"ARRET artefact: rotation inconnue {r} dans {name}")
                paire, ctrl = rot_meta[r]
                arc = canon(r, paire, ctrl, seed)
                if arc in sources:
                    raise SystemExit(f"ARRET doublon local/github: {arc}")
                sources[arc] = {"kind": "github", "artefact": name,
                                "artefact_zip": zpath, "inner": zi.filename}
                gh_est[arc] = zi.file_size  # taille .gz ≈ taille déflatée zip

    missing = sorted(set(expected) - set(sources))
    extra = sorted(set(sources) - set(expected))
    if missing or extra or len(sources) != EXPECTED_TOTAL:
        raise SystemExit(f"ARRET inventaire: total={len(sources)} manquants={len(missing)} {missing[:20]} "
                         f"en_trop={len(extra)} {extra[:20]}")
    n_local = sum(1 for s in sources.values() if s["kind"] == "local")
    log(f"inventaire: {len(sources)} fichiers ({n_local} locaux + {len(sources)-n_local} github), "
        f"attendus extraction {len(expected)}, écart 0")

    # 5) Ordre canonique : rotation, réel puis graines croissantes
    items = []
    for arc, meta in expected.items():
        items.append({"arcname": arc, **meta, "source": sources[arc]})
    items.sort(key=lambda it: (it["rotation"], 0 if it["seed"] is None else 1, it["seed"] or 0))

    # 6) Estimations de taille compressée (plan déterministe)
    for it in items:
        if it["source"]["kind"] == "github":
            it["est_compressed"] = gh_est[it["arcname"]] + len(it["arcname"]) + 120
        else:
            data = open(it["source"]["path"], "rb").read()
            it["est_compressed"] = deflate_size(data) + len(it["arcname"]) + 120
    return items, ext, art


def make_plan(items):
    parts = []
    cur, cur_est = [], 0
    for it in items:
        if cur and cur_est + it["est_compressed"] > EST_CAP:
            parts.append(cur)
            cur, cur_est = [], 0
        cur.append(it)
        cur_est += it["est_compressed"]
    if cur:
        parts.append(cur)
    plan = {"est_cap": EST_CAP, "hard_cap": HARD_CAP, "n_items": len(items), "parts": []}
    for i, part in enumerate(parts, start=1):
        seeds = [it["seed"] for it in part if it["seed"] is not None]
        smin, smax = min(seeds), max(seeds)
        fname = f"pdac-8123-checkpoints-part{i:02d}-s{smin}-s{smax}.zip"
        plan["parts"].append({
            "index": i, "filename": fname,
            "seed_min": smin, "seed_max": smax,
            "rotations": sorted(set(it["rotation"] for it in part)),
            "n_reels": sum(1 for it in part if it["seed"] is None),
            "n_nuls": len(seeds),
            "est_bytes": sum(it["est_compressed"] for it in part),
            "arcnames": [it["arcname"] for it in part],
        })
    return plan


# ---------------------------------------------------------------- lecture source
_zip_cache = {}


def read_source_bytes(src):
    if src["kind"] == "local":
        with open(src["path"], "rb") as f:
            return f.read()
    zpath = src["artefact_zip"]
    zf = _zip_cache.get(zpath)
    if zf is None:
        if len(_zip_cache) >= 4:
            for k in list(_zip_cache):
                _zip_cache.pop(k).close()
        zf = zipfile.ZipFile(zpath)
        _zip_cache[zpath] = zf
    return gzip.decompress(zf.read(src["inner"]))


def extract_score(data):
    d = json.loads(data)
    cur = d
    for k in SCORE_PATH:
        cur = cur[k]
    return cur, d.get("version")


# ---------------------------------------------------------------- parties
def part_marker_path(part):
    return os.path.join(OUT, f".part{part['index']:02d}.verified.json")


def verify_part_zip(zpath, expected_arcnames):
    """Rouvre le zip, recompte, recalcule les SHA, compare au manifeste. Retourne (ok, details)."""
    with zipfile.ZipFile(zpath) as zf:
        names = zf.namelist()
        if names.count(MANIFEST_NAME) != 1:
            return False, {"erreur": f"manifeste présent {names.count(MANIFEST_NAME)} fois"}
        data_names = [n for n in names if n != MANIFEST_NAME]
        if sorted(data_names) != sorted(expected_arcnames):
            return False, {"erreur": "ensemble d'entrées != plan",
                           "n_zip": len(data_names), "n_plan": len(expected_arcnames)}
        manifest = {}
        for line in zf.read(MANIFEST_NAME).decode("utf-8").splitlines():
            if not line.strip():
                continue
            sha, path = line.split("  ", 1)
            manifest[path] = sha
        if sorted(manifest) != sorted(expected_arcnames):
            return False, {"erreur": "manifeste != plan", "n_manifeste": len(manifest)}
        mismatches = []
        for n in data_names:
            if sha256_bytes(zf.read(n)) != manifest[n]:
                mismatches.append(n)
        if mismatches:
            return False, {"erreur": "SHA discordants", "mismatches": mismatches[:20],
                           "n_mismatches": len(mismatches)}
    return True, {"n_entrees_donnees": len(expected_arcnames), "n_entrees_total": len(expected_arcnames) + 1,
                  "ecart_manifest": 0}


def build_part(part, items_by_arc):
    fname = part["filename"]
    final = os.path.join(OUT, fname)
    marker = part_marker_path(part)
    tmp = final + ".tmp"

    # Reprise : partie déjà vérifiée et intacte -> sauter
    if os.path.exists(final) and os.path.exists(marker):
        mk = json.load(open(marker, encoding="utf-8"))
        if mk.get("sha256") == sha256_file(final) and mk.get("ecart_manifest") == 0:
            log(f"partie {part['index']:02d} {fname}: déjà vérifiée, sautée")
            return mk
        log(f"partie {part['index']:02d}: marqueur présent mais SHA discordant, reconstruction")
    # Reprise : zip final présent sans marqueur (crash après rename) -> vérifier d'abord
    if os.path.exists(final) and not os.path.exists(marker):
        ok, det = verify_part_zip(final, part["arcnames"])
        if ok and os.path.getsize(final) <= HARD_CAP:
            mk = {"index": part["index"], "filename": fname, "sha256": sha256_file(final),
                  "bytes": os.path.getsize(final), **det,
                  "seed_min": part["seed_min"], "seed_max": part["seed_max"],
                  "rotations": part["rotations"], "n_reels": part["n_reels"], "n_nuls": part["n_nuls"],
                  "score_ecarts": mk_score_recheck(part, items_by_arc, final)}
            json.dump(mk, open(marker, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
            log(f"partie {part['index']:02d} {fname}: zip existant revérifié écart 0, marqueur écrit")
            return mk
        log(f"partie {part['index']:02d}: zip existant invalide ({det}), reconstruction")

    if os.path.exists(tmp):
        os.remove(tmp)
    t0 = time.time()
    manifest_lines = []
    score_ecarts = []
    versions = Counter()
    total_raw = 0
    with zipfile.ZipFile(tmp, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for arc in part["arcnames"]:
            it = items_by_arc[arc]
            data = read_source_bytes(it["source"])
            total_raw += len(data)
            sha = sha256_bytes(data)
            score, version = extract_score(data)
            versions[str(version)] += 1
            if score != it["maxsep"]:
                score_ecarts.append({"arcname": arc, "archive": score, "extraction": it["maxsep"]})
            zi = zipfile.ZipInfo(arc, date_time=FIXED_DT)
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.create_system = 3
            zi.external_attr = 0o644 << 16
            zf.writestr(zi, data)
            manifest_lines.append((arc, sha))
        manifest_lines.sort(key=lambda x: x[0])
        manifest_text = "".join(f"{sha}  {arc}\n" for arc, sha in manifest_lines)
        zi = zipfile.ZipInfo(MANIFEST_NAME, date_time=FIXED_DT)
        zi.compress_type = zipfile.ZIP_DEFLATED
        zi.create_system = 3
        zi.external_attr = 0o644 << 16
        zf.writestr(zi, manifest_text.encode("utf-8"))
    if score_ecarts:
        raise SystemExit(f"ARRET partie {part['index']:02d}: {len(score_ecarts)} écarts de score "
                         f"vs extraction: {score_ecarts[:10]}")
    size = os.path.getsize(tmp)
    if size > HARD_CAP:
        raise SystemExit(f"ARRET partie {part['index']:02d}: taille {size} > plafond {HARD_CAP}")
    ok, det = verify_part_zip(tmp, part["arcnames"])
    if not ok:
        raise SystemExit(f"ARRET partie {part['index']:02d}: vérification échouée {det}")
    os.replace(tmp, final)
    mk = {"index": part["index"], "filename": fname, "sha256": sha256_file(final),
          "bytes": os.path.getsize(final), **det,
          "seed_min": part["seed_min"], "seed_max": part["seed_max"],
          "rotations": part["rotations"], "n_reels": part["n_reels"], "n_nuls": part["n_nuls"],
          "raw_bytes": total_raw, "versions": dict(versions),
          "score_ecarts": 0, "duree_s": round(time.time() - t0, 1)}
    json.dump(mk, open(marker, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    log(f"partie {part['index']:02d} {fname}: {det['n_entrees_donnees']} fichiers + manifeste, "
        f"{mk['bytes']} octets, sha256 {mk['sha256'][:16]}…, vérification écart 0, scores écart 0, {mk['duree_s']} s")
    return mk


def mk_score_recheck(part, items_by_arc, zpath):
    """Revérifie les scores depuis le zip (chemin de reprise sans marqueur). Retourne nb d'écarts."""
    ecarts = 0
    with zipfile.ZipFile(zpath) as zf:
        for arc in part["arcnames"]:
            score, _ = extract_score(zf.read(arc))
            if score != items_by_arc[arc]["maxsep"]:
                ecarts += 1
    if ecarts:
        raise SystemExit(f"ARRET reprise partie {part['index']:02d}: {ecarts} écarts de score")
    return 0


# ---------------------------------------------------------------- principal
def main():
    os.makedirs(OUT, exist_ok=True)
    log("=== archive §8.123 : démarrage ===")
    items, ext, art = build_inventory()
    items_by_arc = {it["arcname"]: it for it in items}

    if os.path.exists(PLAN_PATH):
        plan = json.load(open(PLAN_PATH, encoding="utf-8"))
        planned = [a for p in plan["parts"] for a in p["arcnames"]]
        if planned != [it["arcname"] for it in items]:
            raise SystemExit("ARRET: plan existant incompatible avec l'inventaire courant")
        log(f"plan existant réutilisé: {len(plan['parts'])} parties")
    else:
        plan = make_plan(items)
        json.dump(plan, open(PLAN_PATH, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        log(f"plan créé: {len(plan['parts'])} parties, estimation totale "
            f"{sum(p['est_bytes'] for p in plan['parts'])} octets")

    # Carte de provenance des sources (hors zip, pour ne pas altérer le compte d'entrées)
    sources_map = {it["arcname"]: it["source"] for it in items}
    json.dump(sources_map, open(os.path.join(OUT, "sources_8123.json"), "w", encoding="utf-8"),
              indent=1, ensure_ascii=False, sort_keys=True)

    markers = []
    for part in plan["parts"]:
        markers.append(build_part(part, items_by_arc))

    total_files = sum(m["n_entrees_donnees"] for m in markers)
    total_bytes = sum(m["bytes"] for m in markers)
    if total_files != EXPECTED_TOTAL:
        raise SystemExit(f"ARRET total: {total_files} != {EXPECTED_TOTAL}")

    sums_path = os.path.join(OUT, "SHA256SUMS.txt")
    with open(sums_path, "w", encoding="utf-8") as f:
        for m in sorted(markers, key=lambda x: x["filename"]):
            f.write(f"{m['sha256']}  {m['filename']}\n")

    report = {
        "section": "8.123",
        "objet": "Archive des checkpoints §8.123 (CLDN18 + bras couple REG4, PDAC v6.2) — 2 412 master_results.json",
        "date_construction": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "compte_fichiers": total_files,
        "compte_attendu": EXPECTED_TOTAL,
        "venues": {"locaux_v62": sum(1 for it in items if it["source"]["kind"] == "local"),
                   "github_gha": sum(1 for it in items if it["source"]["kind"] == "github"),
                   "run_github": art["run_github"],
                   "artefacts_uniques": art["n_artefacts_uniques"],
                   "zip_artefacts_verifies_sha": art["n_fichiers_zip"]},
        "nommage_archive": "results_fast_v62_8123_r<R>_<paire>_rot_<ctrl>[_nul_sXXXXX]/master_results.json "
                           "(préfixe gha normalisé en v62 et .gz décompressé pour la venue GitHub ; "
                           "provenance par fichier dans sources_8123.json)",
        "manifeste_interne": f"{MANIFEST_NAME} dans chaque partie (sha256sum, trié par chemin)",
        "compression": "ZIP_DEFLATED niveau 6, horodatage zip fixe 1980-01-01 (reproductible)",
        "n_parties": len(markers),
        "taille_totale_octets": total_bytes,
        "taille_totale_mio": round(total_bytes / 1024 / 1024, 2),
        "verification": {
            "manifestes_recalcules_depuis_zip_ecart": 0,
            "scores_maxsep_vs_extraction_8123_ecart": 0,
            "compte_extraction_8123": ext.get("n_scores"),
            "compte_archive": total_files,
            "artefacts_github_sha_ecart": 0,
            "methode": "chaque partie rouverte après écriture : entrées recomptées (données + manifeste), "
                       "SHA-256 recalculé depuis le zip et comparé au manifeste interne ; "
                       "max_separation relu dans chaque master_results.json et comparé à extraction_8123.json",
        },
        "parties": [
            {"fichier": m["filename"], "sha256": m["sha256"], "octets": m["bytes"],
             "mio": round(m["bytes"] / 1024 / 1024, 2),
             "n_fichiers": m["n_entrees_donnees"], "n_entrees_zip": m["n_entrees_total"],
             "n_reels": m["n_reels"], "n_nuls": m["n_nuls"],
             "graines": f"s{m['seed_min']}–s{m['seed_max']}", "rotations": m["rotations"],
             "ecart_manifest": m["ecart_manifest"], "ecarts_score": m["score_ecarts"]}
            for m in sorted(markers, key=lambda x: x["index"])
        ],
        "fichiers_produits": {
            "dossier": OUT,
            "sha256sums": sums_path,
            "rapport": os.path.join(OUT, "archive_8123_report.json"),
            "plan": PLAN_PATH,
            "sources": os.path.join(OUT, "sources_8123.json"),
            "script": os.path.join(OUT, "build_archive_8123.py"),
            "journal": LOG_PATH,
        },
    }
    json.dump(report, open(os.path.join(OUT, "archive_8123_report.json"), "w", encoding="utf-8"),
              indent=1, ensure_ascii=False)
    log(f"=== TERMINE: {len(markers)} parties, {total_files} fichiers, {total_bytes} octets, "
        f"vérifications écart 0 ===")


if __name__ == "__main__":
    main()
