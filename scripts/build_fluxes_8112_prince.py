#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Construction des flux §8.112 — PRINCE (cBioPortal iAtlas), aveugle
à la réponse. Protocole gelé PROTOCOL_8112_validation_therapeutique.md
(5 déc. 2026 11 h 32 EST, SHA 34559a49...), écrit avant tout accès
aux valeurs de réponse.

Télécharge uniquement : liste des échantillons + expression des
13 gènes (12 marqueurs + KRAS contrôle) via l'API publique
cBioPortal. Aucune donnée clinique n'est lue ici. Archive les JSON
bruts sous data_8112/, applique les portes du protocole §2, écrit
pdac_8112_prince_fluxes.csv (step + flux, tri KRAS croissant) et
pdac_8112_prince_jointure.csv (patient/échantillon/step/KRAS,
sans réponse).
Usage : python3 build_fluxes_8112_prince.py
"""
import hashlib
import json
import math
import urllib.request

PDAC = "/home/hatch/workspace/runs/pdac-v6"
DATA = PDAC + "/data_8112"
STUDY = "paad_iatlas_prince_2022"
PROFILE = "paad_iatlas_prince_2022_rna_seq_mrna"
API = "https://www.cbioportal.org/api"

FLUX = [("PGC", 5225), ("REG4", 83998), ("CLDN18", 51208),
        ("MUC17", 140453), ("MUCL3", 135656), ("CR2", 1380),
        ("KRT20", 54474), ("MUC2", 4583), ("GSTM1", 2944),
        ("CEACAM5", 1048), ("CLCA1", 1179), ("MUC16", 94025)]
CONTROLE = ("KRAS", 3845)


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def get_json(url, payload=None):
    # curl (urllib tronque la grosse réponse POST : IncompleteRead,
    # constaté 5 déc. 2026) ; 4 essais, échec nommé.
    import subprocess
    cmd = ["curl", "-s", "-f", "-H", "Accept: application/json"]
    if payload is not None:
        cmd += ["-H", "Content-Type: application/json",
                "-d", json.dumps(payload)]
    cmd.append(url)
    last = None
    for _ in range(4):
        r = subprocess.run(cmd, capture_output=True, timeout=180)
        if r.returncode == 0 and r.stdout:
            try:
                return r.stdout, json.loads(r.stdout.decode("utf-8"))
            except Exception as e:
                last = e
        else:
            last = f"curl exit {r.returncode} {r.stderr[:200]!r}"
    raise SystemExit(f"ARRET reseau apres 4 essais {url}: {last}")


def variance(xs):
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def main():
    # 1. Échantillons
    url_s = f"{API}/studies/{STUDY}/samples?projection=SUMMARY"
    raw_s, samples = get_json(url_s)
    with open(f"{DATA}/prince_samples.json", "wb") as f:
        f.write(raw_s)
    print(f"samples: {len(samples)} sha256={sha_bytes(raw_s)} url={url_s}")
    sample_ids = sorted(s["sampleId"] for s in samples)
    patient_of = {s["sampleId"]: s["patientId"] for s in samples}

    # 2. Expression 13 gènes x tous échantillons
    entrez = [e for _, e in FLUX] + [CONTROLE[1]]
    url_e = (f"{API}/molecular-profiles/{PROFILE}"
             f"/molecular-data/fetch?projection=SUMMARY")
    raw_e, expr = get_json(url_e, {"entrezGeneIds": entrez,
                                   "sampleIds": sample_ids})
    with open(f"{DATA}/prince_expression_13genes.json", "wb") as f:
        f.write(raw_e)
    print(f"expression records: {len(expr)} sha256={sha_bytes(raw_e)}")
    print(f"url={url_e} entrez={entrez}")

    # valeur[sampleId][entrez] ; doublon = arrêt nommé
    val = {}
    for rec in expr:
        sid, eid, v = rec["sampleId"], int(rec["entrezGeneId"]), rec["value"]
        if v is None:
            continue
        v = float(v)
        if not math.isfinite(v):
            continue
        if eid in val.setdefault(sid, {}):
            raise SystemExit(f"ARRET porte: doublon {sid} entrez {eid}")
        val[sid][eid] = v

    # 3. Un échantillon par patient : premier sampleId lexicographique
    #    parmi les échantillons du patient présents dans le profil
    by_patient = {}
    for sid in sample_ids:
        if sid in val:
            by_patient.setdefault(patient_of[sid], []).append(sid)
    retenus = {p: sorted(sids)[0] for p, sids in by_patient.items()}
    print(f"patients avec expression: {len(retenus)}")
    if len(retenus) < 40:
        raise SystemExit("ARRET porte 1: n patients < 40")

    # 4. Portes flux / contrôle
    flux_ok, flux_retires = [], []
    for nom, eid in FLUX:
        xs = [val[sid].get(eid) for sid in retenus.values()]
        if any(x is None for x in xs):
            flux_retires.append((nom, "absent/incomplet"))
        elif variance(xs) == 0.0:
            flux_retires.append((nom, "variance nulle"))
        else:
            flux_ok.append((nom, eid))
    print(f"flux retenus ({len(flux_ok)}): {[n for n, _ in flux_ok]}")
    print(f"flux retires: {flux_retires}")
    if len(flux_ok) < 8:
        raise SystemExit("ARRET porte 2: moins de 8 flux")
    kras = {sid: val[sid].get(CONTROLE[1]) for sid in retenus.values()}
    if any(v is None for v in kras.values()):
        raise SystemExit("ARRET porte 3: KRAS incomplet")
    if variance(list(kras.values())) == 0.0:
        raise SystemExit("ARRET porte 3: KRAS variance nulle")

    # 5. Tri KRAS croissant, égalités par sampleId ; step = rang
    lignes = sorted(retenus.items(),
                    key=lambda kv: (kras[kv[1]], kv[1]))
    csv_path = f"{PDAC}/pdac_8112_prince_fluxes.csv"
    with open(csv_path, "w", encoding="utf-8") as f:
        f.write("step," + ",".join(n for n, _ in flux_ok) + "\n")
        for step, (pat, sid) in enumerate(lignes):
            f.write(str(step) + "," + ",".join(
                repr(val[sid][eid]) for _, eid in flux_ok) + "\n")
    joint_path = f"{PDAC}/pdac_8112_prince_jointure.csv"
    with open(joint_path, "w", encoding="utf-8") as f:
        f.write("step,patientId,sampleId,KRAS\n")
        for step, (pat, sid) in enumerate(lignes):
            f.write(f"{step},{pat},{sid},{kras[sid]!r}\n")
    for p in (csv_path, joint_path):
        with open(p, "rb") as f:
            print(f"{p} sha256={sha_bytes(f.read())}")
    print(f"n={len(lignes)} flux={len(flux_ok)} "
          f"KRAS min={min(kras.values())} max={max(kras.values())}")


if __name__ == "__main__":
    main()
