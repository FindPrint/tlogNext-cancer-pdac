#!/usr/bin/env python3
# COPIE DOCUMENTÉE §8.113 variante B — minimum de strate abaissé à 7.
# Original gelé : nulls_lot_next/scripts/build_null_895_stratifie.py
# SHA-256 d93eb2f69fe2bcdc492873ad20b8ae5864e66143c8c16e0f45b2155491e6aaf2
# (jamais modifié). Diff minimal et nommé, gelé dans
# PROTOCOL_8113_gse313117_variantes.md §1 variante B (décision Zackary
# 5 déc. 2026 13h27 « Les deux variantes ») : MIN_STRATUM 10 -> 7, plus
# cet en-tête. Aucun autre changement d'algorithme ni de garde.
# Tests (protocole §1) : rejet strate de 6 ; non-régression octet à
# octet vs original sur strate 57/22 à graine égale.
"""Construction d'UN nul stratifié — successeur de build_null_894.py (§8.106).

Méthode de base inchangée (builder gelé, SHA-256
298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683) :
permutation de lignes ENTIÈRES (les flux d'une tumeur / d'une frame
voyagent ensemble), colonne de contrôle INCHANGÉE, --control explicite
et obligatoire, mêmes assertions de base, même sortie (CSV nul + son
SHA-256 sur stdout, "SHA256 <sha> <fichier>").

SEUL CHANGEMENT (§8.106, nul plus strict qui préserve la structure) :
la permutation est restreinte À L'INTÉRIEUR de chaque strate. Une ligne
ne peut recevoir que les flux d'une ligne de la MÊME strate ; la
colonne de contrôle et l'appartenance aux strates sont préservées
ligne par ligne, et les marginales de chaque strate sont conservées.

Interface des strates (choix documenté, protocole §8.106) :
--strata <fichier.csv> OBLIGATOIRE, fichier séparé à deux colonnes
exactes "step,strate" : step = 0..n-1 (aligné sur les lignes du CSV
réel, dans l'ordre), strate = étiquette non vide. Le fichier de strates
est SÉPARÉ du CSV de flux à dessein : une colonne de strate dans le CSV
de flux serait lue par le pipeline comme un flux analysé. Le pipeline
ne voit jamais les strates ; elles vivent dans le harnais de nul.

Algorithme gelé :
  rng = np.random.default_rng(graine)
  perm = identité
  pour chaque étiquette de strate, dans l'ordre TRIÉ des étiquettes :
      idx = positions (croissantes) de la strate
      perm[idx] = idx[rng.permutation(len(idx))]
  nul[autres colonnes] = réel[autres colonnes][perm]
Cas particulier : une seule strate = toutes les lignes -> un seul tirage
rng.permutation(n), sortie IDENTIQUE octet à octet à build_null_894.py
(même graine, même réel, même contrôle) — non-régression testée.

Gardes (échec explicite, aucun CSV écrit) : contrôle absent/non unique ;
fichier de strates illisible, colonnes != [step, strate], step != 0..n-1,
étiquette vide/manquante, strate de taille < 10 (minimum du protocole
§8.106 : en dessous, trop peu de permutations distinctes et le nul reste
trop proche du réel pour ces lignes), valeur manquante dans le réel.

Ne pas modifier : toute évolution passe par un nouveau fichier.

Usage :
  python3 build_null_895_stratifie.py --real <csv reel> --seed <graine> \
      --control <nom> --strata <fichier step,strate> --out <csv nul>
"""
import argparse
import hashlib
import sys
from collections import Counter

import numpy as np
import pandas as pd

MIN_STRATUM = 7


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def build_nul(src_path, seed, control, strata_path, out_path):
    df = pd.read_csv(src_path)
    cols = list(df.columns)
    if cols.count(control) != 1:
        raise ValueError(
            f"contrôle {control!r} absent ou non unique dans {src_path} "
            f"(colonnes : {cols})")
    sdf = pd.read_csv(strata_path, dtype={"strate": str})
    if list(sdf.columns) != ["step", "strate"]:
        raise ValueError(
            f"fichier de strates {strata_path} : colonnes attendues "
            f"['step', 'strate'], lues {list(sdf.columns)}")
    n = len(df)
    if len(sdf) != n or sdf["step"].tolist() != list(range(n)):
        raise ValueError(
            f"fichier de strates {strata_path} : step doit valoir "
            f"0..{n - 1} dans l'ordre ({len(sdf)} lignes lues)")
    labels = sdf["strate"].tolist()
    if any(not isinstance(x, str) or not x.strip() for x in labels):
        raise ValueError(f"fichier de strates {strata_path} : étiquette vide")
    counts = Counter(labels)
    small = {k: v for k, v in counts.items() if v < MIN_STRATUM}
    if small:
        raise ValueError(
            f"strates sous le minimum {MIN_STRATUM} du protocole §8.106 : "
            f"{small} (tailles : {dict(counts)})")
    idx_ctrl = cols.index(control)
    others = [i for i in range(len(cols)) if i != idx_ctrl]
    rng = np.random.default_rng(seed)
    perm = np.arange(n)
    for label in sorted(counts):
        pos = np.array([i for i, x in enumerate(labels) if x == label])
        perm[pos] = pos[rng.permutation(len(pos))]
    nul = df.copy()
    nul.iloc[:, others] = df.iloc[:, others].to_numpy()[perm]
    # Assertions : base 894 + strates.
    assert (nul[control].values == df[control].values).all()
    other_cols = [c for c in cols if c != control]
    assert sorted(map(tuple, nul[other_cols].values.tolist())) == sorted(
        map(tuple, df[other_cols].values.tolist()))
    assert not nul.isna().any().any()
    # Appartenance aux strates préservée ligne par ligne : la ligne source
    # de chaque position est dans la même strate que la position.
    assert all(labels[perm[i]] == labels[i] for i in range(n))
    # Marginales par strate conservées (multiset des lignes par strate).
    for label in counts:
        pos = [i for i, x in enumerate(labels) if x == label]
        assert sorted(map(tuple, nul[other_cols].values[pos].tolist())) == \
            sorted(map(tuple, df[other_cols].values[pos].tolist()))
    nul.to_csv(out_path, index=False)
    return sha(out_path)


def main():
    ap = argparse.ArgumentParser(
        description="Construit un nul stratifié (successeur de build_null_894.py, "
                    "permutation intra-strate, contrôle et strates explicites).")
    ap.add_argument("--real", required=True, help="CSV réel d'entrée")
    ap.add_argument("--seed", required=True, type=int, help="Graine (ex. 10001)")
    ap.add_argument("--control", required=True, help="Nom de la colonne de contrôle (ex. step)")
    ap.add_argument("--strata", required=True,
                    help="Fichier CSV step,strate aligné sur le réel")
    ap.add_argument("--out", required=True, help="CSV nul de sortie")
    args = ap.parse_args()
    s = build_nul(args.real, args.seed, args.control, args.strata, args.out)
    print(f"SHA256 {s} {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
