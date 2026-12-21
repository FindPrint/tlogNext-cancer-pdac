#!/usr/bin/env python3
"""Vérification vague 19 (§8.124–§8.126) : nombres + SHAs + URLs + identifiants
graines/runs, source FR vs traduction EN (un ou plusieurs fichiers).
Adaptation de verify_wave_18.py (logique nombres/SHA strictement identique :
virgule décimale FR -> point, milliers espace FR -> virgule EN).
Ajustements nommés par rapport à verify_wave_18.py :
- docstring mis à jour (vague 19, §8.124–§8.126) ;
- retrait des deux neutralisations spécifiques à la vague 18
  ("TCGA Samples: 11,080", "Finally, 15,819") : chaînes absentes des
  sources vague 19, inertes ; toutes les neutralisations génériques
  sont conservées à l'identique ;
- ajout d'une neutralisation analogue à la règle §(\\d+) (\\d{3}) de la
  vague 18 : "+(\\d) (\\d{3})" -> "+\\1;\\2". Motif : en FR, "T+2 100,00"
  (§8.124, rotation 1) est lu par numbers_fr comme le nombre à milliers
  "2 100,00" (= 2100.00) alors qu'il s'agit de l'indice T+2 suivi de
  100,00 %. Une seule occurrence dans les trois sources vague 19 ;
  la traduction EN "T+2 100.00%" est fidèle et inchangée.
Usage : verify_wave_19.py SRC_FILE TR_FILE [TR_FILE ...]
"""
import re, sys
from collections import Counter

SRC_FILE = sys.argv[1]
src = open(SRC_FILE, encoding="utf-8").read()
tr = "\n".join(open(f, encoding="utf-8").read() for f in sys.argv[2:])

def neutralize(t):
    t = re.sub(r"\[(\d{1,3}(?:,\d{1,3})+)\]",
               lambda m: "[" + m.group(1).replace(",", ";") + "]", t)
    t = re.sub(r"\{(\d{1,3}(?:,\d{1,3})+)\}",
               lambda m: "{" + m.group(1).replace(",", ";") + "}", t)
    t = re.sub(r"linspace\((\d+),(\d+)", r"linspace(\1;\2", t)
    t = re.sub(r"§(\d+) (\d{3})", r"§\1;\2", t)
    t = re.sub(r"\+(\d) (\d{3})", r"+\1;\2", t)
    t = re.sub(r"\((\d+(?:,\d+){2,})\)",
               lambda m: "(" + m.group(1).replace(",", ";") + ")", t)
    return t

src, tr = neutralize(src), neutralize(tr)

def numbers_fr(t):
    toks = []
    pat = re.compile(r"\d+\.\d+(?:\.\d+)*|(?<![0-9A-Za-z])\d{1,3}(?:[ \u00a0\u202f]\d{3})+(?:,\d+)?(?!\d)|\d+,\d+|\d+")
    for m in pat.finditer(t):
        s = m.group(0).replace(" ", "").replace("\u00a0", "").replace("\u202f", "").replace(",", ".")
        toks.append(s)
    return Counter(toks)

def numbers_en(t):
    toks = []
    pat = re.compile(r"\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)+|\d+")
    for m in pat.finditer(t):
        s = m.group(0).replace(",", "")
        toks.append(s)
    return Counter(toks)

def shas(t):
    full = Counter(re.findall(r"[0-9a-f]{64}", t))
    trunc = Counter(re.findall(r"([0-9a-f]{6,12})…", t))
    return full, trunc

def urls(t):
    return Counter(re.findall(r"https?://[^\s)\"'<>]+", t))

def idents(t):
    seeds = Counter(re.findall(r"\bs\d{4,5}\b", t))
    runs = Counter(re.findall(r"\br\d{1,2}\b", t))
    return seeds, runs

def report(name, a, b):
    only_a = a - b
    only_b = b - a
    print(f"{name}: source={sum(a.values())} trad={sum(b.values())} "
          f"manquant_trad={sum(only_a.values())} en_trop={sum(only_b.values())}")
    for k, v in sorted(only_a.items()):
        print(f"  MANQUANT dans trad: {k!r} x{v}")
    for k, v in sorted(only_b.items()):
        print(f"  EN TROP dans trad: {k!r} x{v}")
    return sum(only_a.values()) + sum(only_b.values())

ns, ts = numbers_fr(src), numbers_en(tr)
fs, trs = shas(src)
ft, trt = shas(tr)
ss, rs = idents(src)
st, rt = idents(tr)

d = 0
d += report("NOMBRES", ns, ts)
d += report("SHA complets", fs, ft)
d += report("SHA tronqués", trs, trt)
d += report("URL", urls(src), urls(tr))
d += report("Identifiants graines (sNNNNN)", ss, st)
d += report("Identifiants runs (rNN)", rs, rt)
print("TOTAL DIFFÉRENCES:", d)
print("VERDICT:", "PASS - 0 differences" if d == 0 else "FAIL")
