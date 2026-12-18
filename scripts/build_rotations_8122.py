#!/usr/bin/env python3
"""Construction des 24 CSV de rotation §8.122 (16 déc. 2026).

Protocole gelé : PROTOCOL_8122_rotation_fragiles.md (SHA consigné au rapport).
Mécanique §8.44 dédoublonnée : colonne 0 = flux de contrôle (valeurs réelles),
lignes ordonnées par le contrôle croissant (tri STABLE : à égalité, l'ordre
d'origine du CSV de paire — KRAS croissant — est conservé), puis les 11 autres
flux dans l'ordre v4. Le contrôle n'apparaît qu'une fois, jamais analysé.
Aucune valeur recalculée/imputée/mise à l'échelle : valeurs du CSV de paire,
réordonnées. Vérifications : SHA des CSV de paire, unicité du contrôle,
ordre croissant, multiset des lignes (flux) identique au CSV de paire, 0 NaN.
Sorties : pdac_8122_<paire>_rot_<controle>.csv + rotations_8122_sha.json.
"""
import hashlib
import json

import numpy as np
import pandas as pd

BASE = "/home/hatch/workspace/runs/pdac-v6"
FLUX = ["PGC", "REG4", "CLDN18", "MUC17", "MUCL3", "CR2", "KRT20",
        "MUC2", "GSTM1", "CEACAM5", "CLCA1", "MUC16"]
PAIRES = {
    "gse181273": ("pdac_8115_gse181273_fluxes.csv",
                  "e44cd3907e0e410b9659654c53b129e89de802d3952a9a514badd3fc13ca0c13"),
    "gse184585": ("pdac_899_gse184585_fluxes.csv",
                  "07540af57ef27974178036ea333f4ad51d9a19e49d7993f1d997b80fe6b99d13"),
}


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def main():
    out = {}
    r = 0
    for paire, (src, sha_attendu) in PAIRES.items():
        path = f"{BASE}/{src}"
        assert sha(path) == sha_attendu, f"{src}: SHA != gel §8.122"
        df = pd.read_csv(path)
        assert list(df.columns) == ["step"] + FLUX, f"{src}: colonnes inattendues"
        assert not df.isna().any().any(), f"{src}: NaN"
        base_rows = sorted(map(tuple, df[FLUX].values.tolist()))
        for ctrl in FLUX:
            # tri stable par le contrôle croissant (kind='stable')
            order = df[ctrl].sort_values(kind="stable").index
            rot = df.loc[order, [ctrl] + [f for f in FLUX if f != ctrl]]
            rot = rot.reset_index(drop=True)
            assert list(rot.columns).count(ctrl) == 1
            assert rot.shape == (len(df), 12)
            assert (np.diff(rot[ctrl].values) >= 0).all(), f"{paire} {ctrl}: ordre non croissant"
            assert sorted(map(tuple, rot[FLUX].values.tolist())) == base_rows, \
                f"{paire} {ctrl}: multiset des lignes != CSV de paire"
            dst = f"{BASE}/pdac_8122_{paire}_rot_{ctrl.lower()}.csv"
            rot.to_csv(dst, index=False)
            out[f"r{r}_{paire}_{ctrl}"] = {
                "rotation": r, "paire": paire, "controle": ctrl,
                "fichier": dst.split("/")[-1], "sha256": sha(dst),
                "n": int(len(rot)),
                "graines": [13001 + r * 200, 13200 + r * 200],
                "graines_locales": [13001 + r * 200, 13005 + r * 200],
                "graines_github": [13006 + r * 200, 13200 + r * 200],
            }
            print(f"r{r} {paire} ctrl={ctrl} n={len(rot)} {dst.split('/')[-1]} {out[f'r{r}_{paire}_{ctrl}']['sha256']}")
            r += 1
    assert r == 24
    json.dump(out, open(f"{BASE}/rotations_8122_sha.json", "w"), indent=1)
    print("écrit: rotations_8122_sha.json (24 rotations)")


if __name__ == "__main__":
    main()
