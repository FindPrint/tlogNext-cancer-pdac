#!/usr/bin/env python3
"""Vérification vague 21 (§8.128 mise à jour + §8.129) : nombres + SHAs
+ URLs + identifiants graines/runs + structure titres/tableaux, source FR
vs traduction EN (un ou plusieurs fichiers).
Adaptation de verify_wave_20.py : logique nombres/SHA/URL/graines/runs et
toutes les neutralisations strictement identiques, aucune neutralisation
ajoutée ni retirée ; ajout du seul contrôle de structure (séquence des
niveaux de titres, séquence des nombres de « | » par ligne de tableau).
Usage : verify_wave_21.py SRC_FILE TR_FILE [TR_FILE ...]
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

raw_src, raw_tr = src, tr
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
def structure(t):
    headings = [len(m.group(1)) for m in re.finditer(r"^(#{1,6}) ", t, re.M)]
    tables = [line.count("|") for line in t.splitlines()
              if line.lstrip().startswith("|")]
    return headings, tables

hs, ts_ = structure(raw_src)
ht, tt = structure(raw_tr)
for name, a, b in (("STRUCTURE titres (niveaux)", hs, ht),
                   ("STRUCTURE tableaux (| par ligne)", ts_, tt)):
    ok = a == b
    print(f"{name}: source={len(a)} trad={len(b)} "
          f"{'identique' if ok else 'DIFFÉRENT'}")
    if not ok:
        print(f"  source: {a}")
        print(f"  trad:   {b}")
        d += 1

print("TOTAL DIFFÉRENCES:", d)
print("VERDICT:", "PASS - 0 differences" if d == 0 else "FAIL")
