#!/usr/bin/env python3
"""Construction des 3 rotations §8.124 + fichiers de strates permutés (19 déc. 2026).

Protocole gelé : PROTOCOL_8124_cldn18_stratifie.md.
Mécanique §8.122/§8.123 : colonne 0 = contrôle CLDN18 (valeurs réelles),
lignes ordonnées par CLDN18 croissant (tri STABLE), puis les autres flux
dans l'ordre d'origine ; le contrôle n'apparaît qu'une fois, jamais analysé.
Les strates (fichiers §8.106/§8.113, alignées sur l'ordre `step` des CSV
de flux sources) sont permutées par LA MÊME permutation stable : chaque
échantillon garde sa strate. Le builder 895 reçoit le CSV de rotation
(--control CLDN18) et le fichier de strates permuté (step,strate).
Vérifications : SHA des sources et des strates, unicité du contrôle,
ordre croissant, multiset des lignes analysées identique à la source,
effectifs de strates inchangés par la permutation et ≥ 10, cible PGC
présente, 0 NaN, égalités CLDN18 comptées.
Sorties : pdac_8124_<paire>_rot_cldn18.csv, strates_8124_<paire>.csv,
rotations_8124_sha.json.
"""
import hashlib
import json

import numpy as np
import pandas as pd

BASE = "/home/hatch/workspace/runs/pdac-v6"

SOURCES = {
    "tcga_v4": ("pdac_tcga_fluxes_v4.csv",
                "e7a2adaba5a0ef6858b665251d56d40a26eb9edd116370bf2c686c752213a0b0",
                ["PGC", "REG4", "CLDN18", "MUC17", "DPCR1", "CR2", "KRT20",
                 "MUC2", "GSTM1", "CEACAM5", "CLCA1", "MUC16"],
                "strates_8106/strates_8106_tcga_v4.csv",
                "7e858e9bfe8267d78205fde452b216bb5954e9c832735196bce86337439fc56a"),
    "icgc": ("pdac_icgc_fluxes.csv",
             "710d41e55d32360b95f81113579eac4b6de023130b77410bd9ac3df906b61941",
             ["PGC", "REG4", "CLDN18", "MUC17", "DPCR1", "CR2", "KRT20",
              "MUC2", "GSTM1", "CEACAM5", "CLCA1", "MUC16"],
             "strates_8106/strates_8106_icgc.csv",
             "1c165f9bd72010d6e87e9bdc54bf17becfe300e8fa9707f7db68317ae552c770"),
    "gse313117": ("pdac_8102_gse313117_fluxes.csv",
                  "6b83243f7ddf26ec2b206373b4f0afaa3808572e336079b4f0ceb0ea999224b7",
                  ["PGC", "REG4", "CLDN18", "MUC17", "MUCL3", "CR2", "KRT20",
                   "MUC2", "GSTM1", "CEACAM5", "CLCA1", "MUC16"],
                  "strates_8113_gse313117_purist_tempus.csv",
                  "9354a00aa6e36158eccb4932c707380ba6d9f0a0fcf1ce14f5a25ba32931ef66"),
}

ROTATIONS = ["tcga_v4", "icgc", "gse313117"]
CTRL = "CLDN18"
CIBLE = "PGC"


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def main():
    out = {"lot": "8124", "controle": CTRL, "cible": CIBLE, "rotations": {}}
    for r, paire in enumerate(ROTATIONS):
        src, sha_src, flux, strat, sha_strat = SOURCES[paire]
        assert sha(f"{BASE}/{src}") == sha_src, f"{src}: SHA source != gel"
        assert sha(f"{BASE}/{strat}") == sha_strat, f"{strat}: SHA strates != gel"
        df = pd.read_csv(f"{BASE}/{src}")
        assert list(df.columns) == ["step"] + flux, f"{src}: colonnes inattendues"
        assert not df.isna().any().any(), f"{src}: NaN"
        assert CIBLE in flux, f"{paire}: cible {CIBLE} absente"
        n = len(df)
        sdf = pd.read_csv(f"{BASE}/{strat}", dtype={"strate": str})
        assert list(sdf.columns) == ["step", "strate"], f"{strat}: colonnes"
        assert len(sdf) == n, f"{paire}: strates {len(sdf)} != flux {n}"
        assert (sdf["step"].values == np.arange(n)).all(), f"{paire}: step strates"
        assert sdf["strate"].notna().all() and (sdf["strate"] != "").all()
        counts_src = sdf["strate"].value_counts().to_dict()
        assert min(counts_src.values()) >= 10, f"{paire}: strate < 10 {counts_src}"
        assert len(counts_src) >= 2

        # Tri stable par CLDN18 croissant (mécanique §8.122/§8.123)
        perm = np.argsort(df[CTRL].values, kind="stable")
        rot = df.iloc[perm].reset_index(drop=True)
        autres = [c for c in flux if c != CTRL]
        rot = rot[[CTRL] + autres]
        assert list(rot.columns).count(CTRL) == 1
        assert (np.diff(rot[CTRL].values) >= 0).all(), f"{paire}: ordre non croissant"
        assert not rot.isna().any().any()
        # Multiset des lignes analysées identique à la source
        a = np.sort(df[flux].values, axis=0)
        b = np.sort(rot[[c for c in flux if c in rot.columns]].values, axis=0)
        assert a.shape == b.shape and np.array_equal(a, b), f"{paire}: multiset"
        # Appariement (CLDN18, ligne) préservé : la ligne permutée i = source perm[i]
        assert np.array_equal(rot[CTRL].values, df[CTRL].values[perm])

        vals, cnts = np.unique(df[CTRL].values, return_counts=True)
        egalites = int((cnts > 1).sum())
        lignes_egalite = int(cnts[cnts > 1].sum())

        rot_path = f"{BASE}/pdac_8124_{paire}_rot_cldn18.csv"
        rot.to_csv(rot_path, index=False)

        # Strates permutées par la même permutation
        sdf2 = pd.DataFrame({"step": np.arange(n), "strate": sdf["strate"].values[perm]})
        counts2 = sdf2["strate"].value_counts().to_dict()
        assert counts2 == counts_src, f"{paire}: effectifs de strates modifiés"
        strat_path = f"{BASE}/strates_8124_{paire}.csv"
        sdf2.to_csv(strat_path, index=False)

        out["rotations"][paire] = {
            "r": r, "n": n, "source": src, "sha_source": sha_src,
            "strates_source": strat, "sha_strates_source": sha_strat,
            "csv": f"pdac_8124_{paire}_rot_cldn18.csv", "sha_csv": sha(rot_path),
            "strates": f"strates_8124_{paire}.csv", "sha_strates": sha(strat_path),
            "effectifs_strates": {k: int(v) for k, v in sorted(counts_src.items())},
            "cldn18_distinctes": int(len(vals)),
            "cldn18_valeurs_egales": egalites,
            "cldn18_lignes_en_egalite": lignes_egalite,
            "flux_analyses": autres, "cible": CIBLE,
        }
        print(f"r{r} {paire}: n={n} csv={out['rotations'][paire]['sha_csv'][:12]} "
              f"strates={counts_src} egalites={egalites} ({lignes_egalite} lignes)")
    with open(f"{BASE}/rotations_8124_sha.json", "w") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    print("OK rotations_8124_sha.json")


if __name__ == "__main__":
    main()
