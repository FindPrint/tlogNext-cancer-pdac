#!/usr/bin/env python3
"""Construction des 10 CSV de rotation §8.129 (22 déc. 2026).

Protocole gelé : PROTOCOL_8129_gdc_profondeur.md.
GDC_ORGANOID (44 organoïdes) en profondeur : les 10 flux restants comme
contrôle à tour de rôle (CLDN18 et REG4 déjà faits §8.125 r3/r9 ; KRAS
= axe du registre, jamais un flux). Ordre v4 : PGC, MUC17, MUCL3, CR2,
KRT20, MUC2, GSTM1, CEACAM5, CLCA1, MUC16.
Mécanique §8.122/§8.125 : colonne 0 = contrôle (valeurs réelles), lignes
ordonnées par le contrôle croissant (tri STABLE), puis les 11 autres flux
dans l'ordre v4 d'origine. Le contrôle n'apparaît qu'une fois, jamais
analysé. Cible PGC première colonne analysée, sauf rotation PGC où le
cas diagonal bascule sur REG4 (précédent §8.122, signalé par le pipeline).
Source : pdac_885_gdc_organoid_fluxes.csv (SHA gelé §8.85/§8.125).
Vérifications : SHA de la source, unicité du contrôle, ordre croissant,
multiset des lignes analysées identique à la source, reconstruction par
tri stable exacte, cible première analysée, 0 NaN, distinctes/égalités
par contrôle.
Sorties : pdac_8129_gdc_organoid_rot_<controle>.csv +
rotations_8129_sha.json. Argument optionnel : dossier de sortie (défaut :
dossier du lot) — contrôle de régénération sans écraser les CSV gelés.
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
SOURCE = ("pdac_885_gdc_organoid_fluxes.csv",
          "a83b98175bdbc33525ba8a175aa898504d2cc44125b891d0902c6c6c26345eaf")
CONTROLES = ["PGC", "MUC17", "MUCL3", "CR2", "KRT20",
             "MUC2", "GSTM1", "CEACAM5", "CLCA1", "MUC16"]


def cible(ctrl):
    return "REG4" if ctrl == "PGC" else "PGC"


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def main():
    src, sha_attendu = SOURCE
    path = f"{BASE}/{src}"
    assert sha(path) == sha_attendu, f"{src}: SHA != gel §8.85/§8.125"
    df = pd.read_csv(path)
    assert list(df.columns) == ["step"] + FLUX, f"{src}: colonnes inattendues"
    assert len(df) == 44, f"{src}: n={len(df)} != 44"
    assert not df.isna().any().any(), f"{src}: NaN"
    out = {"lot": "8129", "rotations": {}}
    for r, ctrl in enumerate(CONTROLES):
        cib = cible(ctrl)
        perm = np.argsort(df[ctrl].values, kind="stable")
        rot = df.iloc[perm].reset_index(drop=True)
        autres = [c for c in FLUX if c != ctrl]
        rot = rot[[ctrl] + autres]
        assert list(rot.columns).count(ctrl) == 1
        assert rot.columns[1] == cib, f"{ctrl}: cible {cib} pas première analysée"
        assert (np.diff(rot[ctrl].values) >= 0).all(), f"{ctrl}: ordre"
        assert not rot.isna().any().any()
        a = np.sort(df[FLUX].values, axis=0)
        b = np.sort(rot[FLUX].values, axis=0)
        assert np.array_equal(a, b), f"{ctrl}: multiset"
        assert np.array_equal(rot[ctrl].values, df[ctrl].values[perm])
        # reconstruction exacte ligne à ligne par tri stable
        assert np.array_equal(rot[autres].values, df[autres].values[perm])
        vals, cnts = np.unique(df[ctrl].values, return_counts=True)
        egalites = int((cnts > 1).sum())
        lignes = int(cnts[cnts > 1].sum())
        nom = f"pdac_8129_gdc_organoid_rot_{ctrl.lower()}.csv"
        rot_path = os.path.join(OUT, nom)
        rot.to_csv(rot_path, index=False)
        out["rotations"][f"r{r}"] = {
            "paire": "gdc_organoid", "controle": ctrl, "n": int(len(df)),
            "source": src, "sha_source": sha_attendu,
            "csv": nom, "sha_csv": sha(rot_path),
            "distinctes": int(len(vals)), "valeurs_egales": egalites,
            "lignes_en_egalite": lignes, "cible": cib,
            "flux_analyses": autres,
            "graines": [28001 + 200 * r, 28200 + 200 * r],
            "graines_locales": [28001 + 200 * r, 28005 + 200 * r],
            "graines_github": [28006 + 200 * r, 28200 + 200 * r],
        }
        print(f"r{r} gdc_organoid {ctrl} (cible {cib}): n={len(df)} "
              f"csv={out['rotations'][f'r{r}']['sha_csv'][:12]} "
              f"distinctes={len(vals)} egalites={egalites} ({lignes} lignes)")
    with open(os.path.join(OUT, "rotations_8129_sha.json"), "w") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    print("OK rotations_8129_sha.json")


if __name__ == "__main__":
    main()
