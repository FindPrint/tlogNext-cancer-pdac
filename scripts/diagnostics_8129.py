#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Diagnostics descriptifs gelés §8.129 — aucun run supplémentaire.

Protocole gelé : PROTOCOL_8129_gdc_profondeur.md §3. Calculés après les
runs, depuis extraction_8129.json (10 rotations nouvelles),
extraction_8125.json (r3 CLDN18, r9 REG4 réutilisés) et
rotations_8129_sha.json (égalités). Ne décident aucun verdict.
  1. Par loupe (12 au total : KRAS registre réutilisé, CLDN18, REG4,
     10 nouvelles) : réel, médiane des nuls, écart réel−médiane, p95,
     rang, % sous plancher, verdict.
  2. Égalités par flux de contrôle (distinctes / valeurs égales /
     lignes en égalité, n=44) — les 12 flux.
  3. Taille n : GDC_ORGANOID n=44 contre les cohortes basculées
     §8.125/§8.127 (n et verdict sous CLDN18) — descriptif, aucune
     inférence causale n→verdict.
Sortie : diagnostics_8129.json. Usage : python3 diagnostics_8129.py
"""
import json

PDAC = "/home/hatch/workspace/runs/pdac-v6"

# Cohortes basculées NON→SOLIDE sous CLDN18 (§8.125, §8.127), n gelés
BASCULEES = [
    ("GSE71729", 145), ("GSE62452", 69), ("GSE21501", 132),
    ("GSE194249", 84), ("GSE205154", 218), ("CPTAC-3", 161),
]


def main():
    ext = json.load(open(f"{PDAC}/extraction_8129.json"))
    ext25 = json.load(open(f"{PDAC}/extraction_8125.json"))["rotations"]
    man = json.load(open(f"{PDAC}/rotations_8129_sha.json"))["rotations"]
    loupes = []
    # KRAS registre réutilisé (aucun re-run)
    loupes.append({"loupe": "KRAS (axe registre)", "source": "registre §8.98/§8.125",
                   "reel": 0.2542, "mediane": None, "ecart_reel_moins_mediane": None,
                   "p95": None, "rang": 171, "pct_sous_plancher": 24.0,
                   "verdict": "NON"})
    for cle, loupe in (("r3", "CLDN18"), ("r9", "REG4")):
        x = ext25[cle]
        loupes.append({"loupe": loupe, "source": f"§8.125 {cle} (réutilisé)",
                       "reel": x["reel"]["maxsep"], "mediane": x["mediane_nuls"],
                       "ecart_reel_moins_mediane": x["reel"]["maxsep"] - x["mediane_nuls"],
                       "p95": x["p95_nuls"], "rang": x["rang"],
                       "pct_sous_plancher": x["pct_sous_plancher"],
                       "verdict": x["verdict"]})
    for r in range(10):
        x = ext["rotations"][f"r{r}"]
        loupes.append({"loupe": x["controle"], "source": f"§8.129 r{r}",
                       "reel": x["reel"]["maxsep"], "mediane": x["mediane_nuls"],
                       "ecart_reel_moins_mediane": x["reel"]["maxsep"] - x["mediane_nuls"],
                       "p95": x["p95_nuls"], "rang": x["rang"],
                       "pct_sous_plancher": x["pct_sous_plancher"],
                       "verdict": x["verdict"]})
    egalites = {v["controle"]: {"distinctes": v["distinctes"],
                                "valeurs_egales": v["valeurs_egales"],
                                "lignes_en_egalite": v["lignes_en_egalite"],
                                "n": v["n"]}
                for v in man.values()}
    egalites["CLDN18"] = {"distinctes": 44, "valeurs_egales": 0,
                          "lignes_en_egalite": 0, "n": 44, "source": "§8.125 r3"}
    egalites["REG4"] = {"distinctes": 44, "valeurs_egales": 0,
                        "lignes_en_egalite": 0, "n": 44, "source": "§8.125 r9"}
    out = {"protocole": "PROTOCOL_8129_gdc_profondeur.md §3 (diagnostics gelés)",
           "loupes_12": loupes,
           "egalites_par_controle": egalites,
           "taille_n": {"gdc_organoid": 44,
                        "cohortes_basculees_cldn18": [
                            {"paire": p, "n": n} for p, n in BASCULEES],
                        "lecture": ("descriptif seulement : GDC_ORGANOID est la "
                                    "plus petite cohorte du groupe ; aucune "
                                    "inférence causale n→verdict sans test dédié")}}
    json.dump(out, open(f"{PDAC}/diagnostics_8129.json", "w"),
              indent=2, ensure_ascii=False)
    for l in loupes:
        print(l["loupe"], l["verdict"], "reel", round(l["reel"], 4),
              "rang", l["rang"])
    print("diagnostics_8129.json écrit")


if __name__ == "__main__":
    main()
