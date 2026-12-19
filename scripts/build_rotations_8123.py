#!/usr/bin/env python3
"""Construction des 12 CSV de rotation §8.123 (18 déc. 2026).

Protocole gelé : PROTOCOL_8123_cldn18_solides.md
(SHA-256 5da635016403e5b1486275401cda585d64bf1d728e47e6a90304483346fd38c2).
Mécanique §8.122/§8.44 : colonne 0 = contrôle (valeurs réelles), lignes
ordonnées par le contrôle croissant (tri STABLE), puis les autres flux
dans l'ordre d'origine. Le contrôle n'apparaît qu'une fois, jamais analysé.
Rotations 0-4 : CLDN18 sur 5 cohortes primaires ; 5-9 : REG4 (bras couple) ;
10-11 : IMMUNE/PARP_TCGA, CLDN18 résiduel v4 joint par échantillon
(alignement_8123_tcga.csv, audit_8123_alignement.py) puis tri par CLDN18.
Vérifications : SHA des sources, unicité du contrôle, ordre croissant,
multiset des lignes analysées identique à la source, appariement
(échantillon, CLDN18) conforme à l'audit, 0 NaN, distinctes/égalités.
Sorties : pdac_8123_<paire>_rot_<controle>.csv + rotations_8123_sha.json.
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
                 "MUC2", "GSTM1", "CEACAM5", "CLCA1", "MUC16"]),
    "icgc": ("pdac_icgc_fluxes.csv",
             "710d41e55d32360b95f81113579eac4b6de023130b77410bd9ac3df906b61941",
             ["PGC", "REG4", "CLDN18", "MUC17", "DPCR1", "CR2", "KRT20",
              "MUC2", "GSTM1", "CEACAM5", "CLCA1", "MUC16"]),
    "gse57495": ("pdac_879_geo57495_fluxes.csv",
                 "224f98eb9cc7092e05b490b1e053edd14793e3def147890be0bab567630bb51c",
                 ["PGC", "REG4", "CLDN18", "MUC17", "DPCR1", "CR2", "KRT20",
                  "MUC2", "CEACAM5", "CLCA1", "MUC16"]),
    "gse313117": ("pdac_8102_gse313117_fluxes.csv",
                  "6b83243f7ddf26ec2b206373b4f0afaa3808572e336079b4f0ceb0ea999224b7",
                  ["PGC", "REG4", "CLDN18", "MUC17", "MUCL3", "CR2", "KRT20",
                   "MUC2", "GSTM1", "CEACAM5", "CLCA1", "MUC16"]),
    "gse310252": ("pdac_8109_gse310252_fluxes.csv",
                  "32e874537fc6de7ff3120d5882e24bed1c1e30c47bf664014ebbdc8a0e2a19ed",
                  ["PGC", "REG4", "CLDN18", "MUC17", "MUCL3", "CR2", "KRT20",
                   "MUC2", "GSTM1", "CEACAM5", "CLCA1", "MUC16"]),
    "immune_tcga": ("pdac_immune_tcga_fluxes.csv",
                    "66dbb672ea2a305ea67b51be3f9522a47e5003425f271c9cc4f42bc0427bbd2e",
                    ["CD8A", "CD8B", "CD4", "FOXP3", "CD68", "CD163", "CD274",
                     "PDCD1", "CTLA4", "GZMB", "IFNG", "CD19"]),
    "parp_tcga": ("pdac_tcga_fluxes_parp.csv",
                  "c9549b68280b2f4ca3d9b62020efa21ab97249b10e176de87ec528a0258c4309",
                  ["PARP1", "PARP2", "BRCA1", "BRCA2", "ATM", "ATR", "CHEK1",
                   "CHEK2", "RAD51", "XRCC1", "POLQ", "FANCD2"]),
}

ALIGN_SHA = "6bd236375b3d9b5dd1276e3735f9816a22c2fc44bf4d7a026039d74e071e0bb0"
AUDIT_SHA = "efb47a188947235ea547354578927cdf466c487c5d053757b1cf678fff67c072"

PRIMAIRES = ["tcga_v4", "icgc", "gse57495", "gse313117", "gse310252"]


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def load_source(paire):
    src, sha_attendu, flux = SOURCES[paire]
    path = f"{BASE}/{src}"
    assert sha(path) == sha_attendu, f"{src}: SHA != gel §8.123"
    df = pd.read_csv(path)
    assert list(df.columns) == ["step"] + flux, f"{src}: colonnes inattendues"
    assert not df.isna().any().any(), f"{src}: NaN"
    return df, flux


def write_rotation(out, r, paire, ctrl, rot, flux_source, cible, extra=None):
    assert list(rot.columns).count(ctrl) == 1
    assert (np.diff(rot[ctrl].values) >= 0).all(), f"{paire} {ctrl}: ordre non croissant"
    assert not rot.isna().any().any()
    dst = f"{BASE}/pdac_8123_{paire}_rot_{ctrl.lower()}.csv"
    rot.to_csv(dst, index=False)
    distinctes = int(rot[ctrl].nunique())
    entry = {
        "rotation": r, "paire": paire, "controle": ctrl,
        "fichier": dst.split("/")[-1], "sha256": sha(dst),
        "n": int(len(rot)),
        "n_flux_analyses": int(len(rot.columns) - 1),
        "flux_analyses": list(rot.columns[1:]),
        "cible": cible,
        "controle_valeurs_distinctes": distinctes,
        "controle_egalites": int(len(rot) - distinctes),
        "source": SOURCES[paire][0], "source_sha256": SOURCES[paire][1],
        "graines": [18001 + r * 200, 18200 + r * 200],
        "graines_locales": [18001 + r * 200, 18005 + r * 200],
        "graines_github": [18006 + r * 200, 18200 + r * 200],
    }
    if extra:
        entry.update(extra)
    out[f"r{r}_{paire}_{ctrl}"] = entry
    print(f"r{r} {paire} ctrl={ctrl} n={len(rot)} analyses={entry['n_flux_analyses']} "
          f"cible={cible} distinctes={distinctes} egalites={entry['controle_egalites']} "
          f"{entry['fichier']} {entry['sha256']}")


def main():
    out = {}
    r = 0
    # --- Bras primaire CLDN18 (r0-4) puis bras couple REG4 (r5-9) ---
    for ctrl in ["CLDN18", "REG4"]:
        for paire in PRIMAIRES:
            df, flux = load_source(paire)
            base_rows = sorted(map(tuple, df[flux].values.tolist()))
            order = df[ctrl].sort_values(kind="stable").index
            rot = df.loc[order, [ctrl] + [f for f in flux if f != ctrl]].reset_index(drop=True)
            assert sorted(map(tuple, rot[flux].values.tolist())) == base_rows, \
                f"{paire} {ctrl}: multiset des lignes != source"
            write_rotation(out, r, paire, ctrl, rot, flux, cible="PGC")
            r += 1

    # --- Bras secondaire (r10-11) : CLDN18 joint par échantillon ---
    assert sha(f"{BASE}/alignement_8123_tcga.csv") == ALIGN_SHA, "alignement SHA != gel"
    assert sha(f"{BASE}/audit_8123_alignement.json") == AUDIT_SHA, "audit SHA != gel"
    audit = json.load(open(f"{BASE}/audit_8123_alignement.json"))
    assert audit["ordre_brut_egal_fichier_immune"] is True
    for k in ["maxdiff_flux_v4_reconstruit_vs_csv", "maxdiff_flux_immune_reconstruit_vs_csv",
              "maxdiff_flux_parp_reconstruit_vs_csv", "maxdiff_cldn18_csv_vs_residu"]:
        assert audit[k] < 1e-9, f"audit {k} >= 1e-9"
    align = pd.read_csv(f"{BASE}/alignement_8123_tcga.csv")
    assert len(align) == 178 and align["sample"].nunique() == 178
    assert list(align["rang_brut"]) == list(range(178))
    assert align["cldn18_residu"].nunique() == 178
    v4, _ = load_source("tcga_v4")
    by_v4 = align.sort_values("rang_v4")
    assert np.max(np.abs(by_v4["cldn18_residu"].values - v4["CLDN18"].values)) < 1e-9, \
        "alignement: CLDN18 par rang_v4 != colonne CLDN18 v4"

    for paire, cible in [("immune_tcga", "CD8A"), ("parp_tcga", "PARP1")]:
        df, flux = load_source(paire)
        assert len(df) == 178
        base_rows = sorted(map(tuple, df[flux].values.tolist()))
        joined = df[flux].copy()
        joined.insert(0, "CLDN18", align["cldn18_residu"].values)
        pairing_before = sorted((float(c), tuple(row)) for c, row in
                                zip(joined["CLDN18"].values, joined[flux].values.tolist()))
        order = joined["CLDN18"].sort_values(kind="stable").index
        rot = joined.loc[order].reset_index(drop=True)
        assert sorted(map(tuple, rot[flux].values.tolist())) == base_rows, \
            f"{paire}: multiset des lignes analysées != source"
        pairing_after = sorted((float(c), tuple(row)) for c, row in
                               zip(rot["CLDN18"].values, rot[flux].values.tolist()))
        assert pairing_before == pairing_after, f"{paire}: appariement (CLDN18, ligne) brisé"
        assert sorted(rot["CLDN18"].values.tolist()) == sorted(v4["CLDN18"].values.tolist()), \
            f"{paire}: multiset CLDN18 != colonne CLDN18 v4"
        write_rotation(out, r, paire, "CLDN18", rot, flux, cible=cible,
                       extra={"jointure": "par code-barres d'échantillon (alignement_8123_tcga.csv)",
                              "controle_echelle": "résidu v4 (correction de pureté)",
                              "flux_echelle": "log2(RSEM+1) brut"})
        r += 1

    assert r == 12
    json.dump(out, open(f"{BASE}/rotations_8123_sha.json", "w"), indent=1, ensure_ascii=False)
    print("écrit: rotations_8123_sha.json (12 rotations)")


if __name__ == "__main__":
    main()
