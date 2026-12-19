#!/usr/bin/env python3
"""Construction des 12 CSV de rotation §8.125 (19 déc. 2026).

Protocole gelé : PROTOCOL_8125_rotations_non.md.
Mécanique §8.122/§8.123 : colonne 0 = contrôle (valeurs réelles), lignes
ordonnées par le contrôle croissant (tri STABLE), puis les autres flux
dans l'ordre d'origine. Le contrôle n'apparaît qu'une fois, jamais analysé.
Rotations 0-5 : CLDN18 sur les 6 paires NON ; 6-11 : REG4 (bras couple
apparié), même ordre de paires. Sources = CSV de flux du registre
200 nuls (§8.98, ledger §8.93 : pdac_geo71729_fluxes.csv et
pdac_geo62452_fluxes.csv, pas les variantes v4b/v4c).
Vérifications : SHA des sources, unicité du contrôle, ordre croissant,
multiset des lignes analysées identique à la source, cible PGC présente
(aucun repli nécessaire : PGC est dans les 6 jeux), 0 NaN,
distinctes/égalités par contrôle.
Sorties : pdac_8125_<paire>_rot_<controle>.csv + rotations_8125_sha.json.
"""
import hashlib
import json

import numpy as np
import pandas as pd

BASE = "/home/hatch/workspace/runs/pdac-v6"

FLUX_DPCR1 = ["PGC", "REG4", "CLDN18", "MUC17", "DPCR1", "CR2", "KRT20",
              "MUC2", "GSTM1", "CEACAM5", "CLCA1", "MUC16"]
FLUX_MUCL3 = ["PGC", "REG4", "CLDN18", "MUC17", "MUCL3", "CR2", "KRT20",
              "MUC2", "GSTM1", "CEACAM5", "CLCA1", "MUC16"]
FLUX_11 = ["PGC", "REG4", "CLDN18", "MUC17", "CR2", "KRT20",
           "MUC2", "GSTM1", "CEACAM5", "CLCA1", "MUC16"]

SOURCES = {
    "gse71729": ("pdac_geo71729_fluxes.csv",
                 "7d69fa888f15e9a1a128e149e35f9eeacac106198c33929dfc51e113ee8c0cf1",
                 FLUX_DPCR1),
    "gse62452": ("pdac_geo62452_fluxes.csv",
                 "d7419c0ec3ed649d98ba920411ef5f41a056caa69b38c6b9a5e3ab702cc03abf",
                 FLUX_DPCR1),
    "gse21501": ("pdac_869_geo21501_fluxes.csv",
                 "3d7c1bfe1a4ce02cc7bc4087791e8175efc03338e0643c98463a836e9cd46ba9",
                 FLUX_DPCR1),
    "gdc_organoid": ("pdac_885_gdc_organoid_fluxes.csv",
                     "a83b98175bdbc33525ba8a175aa898504d2cc44125b891d0902c6c6c26345eaf",
                     FLUX_MUCL3),
    "gse194249": ("pdac_888_gse194249_fluxes.csv",
                  "7799a62a6c1145b728e60a2d1126a93b86c28123744c0dc904e454c35ae9aeda",
                  FLUX_11),
    "gse205154": ("pdac_8117_gse205154_fluxes.csv",
                  "847b3e847a6f030c90191e2876331b433a4ff24e940b0d1b01ed87d949cfdf9f",
                  FLUX_MUCL3),
}

PAIRES = ["gse71729", "gse62452", "gse21501", "gdc_organoid",
          "gse194249", "gse205154"]
CONTROLES = ["CLDN18", "REG4"]
CIBLE = "PGC"


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def main():
    out = {"lot": "8125", "cible": CIBLE, "rotations": {}}
    r = 0
    for ctrl in CONTROLES:
        for paire in PAIRES:
            src, sha_attendu, flux = SOURCES[paire]
            path = f"{BASE}/{src}"
            assert sha(path) == sha_attendu, f"{src}: SHA != gel §8.125"
            df = pd.read_csv(path)
            assert list(df.columns) == ["step"] + flux, f"{src}: colonnes inattendues"
            assert not df.isna().any().any(), f"{src}: NaN"
            assert CIBLE in flux and ctrl in flux, f"{paire}: cible/contrôle absent"
            perm = np.argsort(df[ctrl].values, kind="stable")
            rot = df.iloc[perm].reset_index(drop=True)
            autres = [c for c in flux if c != ctrl]
            rot = rot[[ctrl] + autres]
            assert list(rot.columns).count(ctrl) == 1
            assert (np.diff(rot[ctrl].values) >= 0).all(), f"{paire} {ctrl}: ordre"
            assert not rot.isna().any().any()
            a = np.sort(df[flux].values, axis=0)
            b = np.sort(rot[flux].values, axis=0)
            assert np.array_equal(a, b), f"{paire} {ctrl}: multiset"
            assert np.array_equal(rot[ctrl].values, df[ctrl].values[perm])
            vals, cnts = np.unique(df[ctrl].values, return_counts=True)
            egalites = int((cnts > 1).sum())
            lignes = int(cnts[cnts > 1].sum())
            rot_path = f"{BASE}/pdac_8125_{paire}_rot_{ctrl.lower()}.csv"
            rot.to_csv(rot_path, index=False)
            out["rotations"][f"r{r}"] = {
                "paire": paire, "controle": ctrl, "n": int(len(df)),
                "source": src, "sha_source": sha_attendu,
                "csv": f"pdac_8125_{paire}_rot_{ctrl.lower()}.csv",
                "sha_csv": sha(rot_path),
                "distinctes": int(len(vals)), "valeurs_egales": egalites,
                "lignes_en_egalite": lignes, "cible": CIBLE,
                "flux_analyses": autres,
            }
            print(f"r{r} {paire} {ctrl}: n={len(df)} "
                  f"csv={out['rotations'][f'r{r}']['sha_csv'][:12]} "
                  f"egalites={egalites} ({lignes} lignes)")
            r += 1
    with open(f"{BASE}/rotations_8125_sha.json", "w") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    print("OK rotations_8125_sha.json")


if __name__ == "__main__":
    main()
