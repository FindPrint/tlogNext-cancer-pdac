#!/usr/bin/env python3
"""Construction des 2 CSV de rotation §8.127 (21 déc. 2026).

Protocole gelé : PROTOCOL_8127_cptac_loupes.md.
Mécanique §8.122/§8.123/§8.125 : colonne 0 = contrôle (valeurs réelles),
lignes ordonnées par le contrôle croissant (tri STABLE), puis les autres
flux dans l'ordre v4 d'origine. Le contrôle n'apparaît qu'une fois,
jamais analysé. r0 : CLDN18 (bras primaire), r1 : REG4 (bras couple
apparié), sur CPTAC-3 (161 cas, NON §8.126 sous KRAS, jamais rotée).
Source : pdac_8126_cptac_fluxes.csv (SHA gelé §8.126).
Vérifications : SHA de la source, unicité du contrôle, ordre croissant,
multiset des lignes analysées identique à la source, cible PGC première
colonne analysée, 0 NaN, distinctes/égalités par contrôle.
Sorties : pdac_8127_cptac_rot_CLDN18.csv, pdac_8127_cptac_rot_REG4.csv
+ rotations_8127_sha.json. Argument optionnel : dossier de sortie
(défaut : dossier du lot) — sert au contrôle de régénération à
l'identique sans écraser les CSV gelés.
"""
import hashlib
import json
import os
import sys

import numpy as np
import pandas as pd

BASE = "/home/hatch/workspace/runs/pdac-v6"
OUT = sys.argv[1] if len(sys.argv) > 1 else BASE

FLUX = ["PGC", "REG4", "CLDN18", "MUC17", "MUCL3", "CR2", "KRT20",
        "MUC2", "GSTM1", "CEACAM5", "CLCA1", "MUC16"]
SOURCE = ("pdac_8126_cptac_fluxes.csv",
          "6755ade8c72c1cb1fe7f82f549808fdc422b5be705f6d986e39d89c8b2ffef73")
CONTROLES = ["CLDN18", "REG4"]
CIBLE = "PGC"


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def main():
    src, sha_attendu = SOURCE
    path = f"{BASE}/{src}"
    assert sha(path) == sha_attendu, f"{src}: SHA != gel §8.126"
    df = pd.read_csv(path)
    assert list(df.columns) == ["step"] + FLUX, f"{src}: colonnes inattendues"
    assert len(df) == 161, f"{src}: n={len(df)} != 161"
    assert not df.isna().any().any(), f"{src}: NaN"
    out = {"lot": "8127", "cible": CIBLE, "rotations": {}}
    for r, ctrl in enumerate(CONTROLES):
        assert CIBLE in FLUX and ctrl in FLUX, f"{ctrl}: cible/contrôle absent"
        perm = np.argsort(df[ctrl].values, kind="stable")
        rot = df.iloc[perm].reset_index(drop=True)
        autres = [c for c in FLUX if c != ctrl]
        rot = rot[[ctrl] + autres]
        assert list(rot.columns).count(ctrl) == 1
        assert rot.columns[1] == CIBLE, f"{ctrl}: cible pas première analysée"
        assert (np.diff(rot[ctrl].values) >= 0).all(), f"{ctrl}: ordre"
        assert not rot.isna().any().any()
        a = np.sort(df[FLUX].values, axis=0)
        b = np.sort(rot[FLUX].values, axis=0)
        assert np.array_equal(a, b), f"{ctrl}: multiset"
        assert np.array_equal(rot[ctrl].values, df[ctrl].values[perm])
        vals, cnts = np.unique(df[ctrl].values, return_counts=True)
        egalites = int((cnts > 1).sum())
        lignes = int(cnts[cnts > 1].sum())
        nom = f"pdac_8127_cptac_rot_{ctrl}.csv"
        rot_path = os.path.join(OUT, nom)
        # Format %.4f + CRLF = format des CSV préparés le 21 déc.
        # (régénération à l'identique vérifiée octet à octet).
        rot.to_csv(rot_path, index=False, float_format="%.4f",
                   lineterminator="\r\n")
        out["rotations"][f"r{r}"] = {
            "paire": "cptac3", "controle": ctrl, "n": int(len(df)),
            "source": src, "sha_source": sha_attendu,
            "csv": nom, "sha_csv": sha(rot_path),
            "distinctes": int(len(vals)), "valeurs_egales": egalites,
            "lignes_en_egalite": lignes, "cible": CIBLE,
            "flux_analyses": autres,
        }
        print(f"r{r} cptac3 {ctrl}: n={len(df)} "
              f"csv={out['rotations'][f'r{r}']['sha_csv'][:12]} "
              f"egalites={egalites} ({lignes} lignes)")
    with open(os.path.join(OUT, "rotations_8127_sha.json"), "w") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    print("OK rotations_8127_sha.json")


if __name__ == "__main__":
    main()
