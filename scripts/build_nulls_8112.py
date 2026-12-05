#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Nuls §8.112 : permutation des lignes entières de flux, colonne
step inchangée, numpy.random.default_rng(graine).permutation.
Protocole gelé PROTOCOL_8112_validation_therapeutique.md §3.
Usage : python3 build_nulls_8112.py
Écrit pdac_8112_prince_fluxes_nul_s<graine>.csv pour 9811-9820, 42.
Vérifie : contrôle inchangé, même multiset de lignes, 0 NaN, forme.
"""
import csv
import hashlib

import numpy as np

PDAC = "/home/hatch/workspace/runs/pdac-v6"
REAL = f"{PDAC}/pdac_8112_prince_fluxes.csv"
GRAINES = list(range(9811, 9821)) + [42]


def main():
    with open(REAL, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    header, data = rows[0], rows[1:]
    assert header[0] == "step"
    steps = [r[0] for r in data]
    flux = [r[1:] for r in data]
    assert all(all(c.lower() != "nan" and c != "" for c in r) for r in flux)
    for g in GRAINES:
        perm = np.random.default_rng(g).permutation(len(data))
        out = f"{PDAC}/pdac_8112_prince_fluxes_nul_s{g}.csv"
        with open(out, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(header)
            for i, p in enumerate(perm):
                w.writerow([steps[i]] + flux[p])
        # intégrité : multiset de lignes de flux identique
        with open(out, newline="", encoding="utf-8") as f:
            r2 = list(csv.reader(f))
        assert r2[0] == header and [r[0] for r in r2[1:]] == steps
        assert sorted(tuple(r[1:]) for r in r2[1:]) == \
            sorted(tuple(r) for r in flux)
        with open(out, "rb") as f:
            print(out, hashlib.sha256(f.read()).hexdigest())


if __name__ == "__main__":
    main()
