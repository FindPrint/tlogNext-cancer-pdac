#!/usr/bin/env python3
"""Vérification indépendante §8.115 : relit master_results.json par un
chemin distinct (json.load + accès direct), compare à extraction_8115*.json.
Usage: verify_8115_independent.py [--porte]"""
import json, sys
import numpy as np
PDAC="/home/hatch/workspace/runs/pdac-v6"
porte="--porte" in sys.argv
ext=json.load(open(f"{PDAC}/{'extraction_8115_porte.json' if porte else 'extraction_8115.json'}"))
def scores(d):
    j=json.load(open(f"{PDAC}/{d}/master_results.json"))
    m=j["run_pipeline"]["threshold_metadata"]["threshold_optimization"]["best_config"]["metrics"]
    return float(m["max_separation"]), 0.3*m["s_norm"]+0.3*m["stability"]+0.2*m["robustness"]+0.2*m["sharpness"]
graines=list(range(11601,11611)) if porte else list(range(11601,11801))
def dirname(s):
    if 11611<=s<=11790: return f"results_fast_gha_8115_gse181273_nul_s{s}"
    return f"results_fast_v62_8115_gse181273_nul_s{s}"
maxdiff=0.0; n=0
r,mc=scores("results_fast_v62_8115_gse181273"); n+=1
maxdiff=max(maxdiff,abs(r-ext["reel"]["maxsep"]),abs(mc-ext["reel"]["mc"]))
vals=[]
for s in graines:
    v,m=scores(dirname(s)); vals.append(v); n+=1
    maxdiff=max(maxdiff,abs(v-ext["nuls_maxsep"][f"s{s}"]),abs(m-ext["nuls_mc"][f"s{s}"]))
v42,_=scores("results_fast_v62_8115_gse181273_nul_s42"); n+=1
maxdiff=max(maxdiff,abs(v42-ext["s42"]["maxsep"]))
vals=np.array(vals)
p95=float(np.percentile(vals,95)); med=float(np.median(vals))
pct=float(100*np.mean((r-vals)>0.07))
print(f"runs relus {n}, ecart max scores {maxdiff:.3e}")
print(f"p95 {p95:.10f} vs {ext['p95_nuls']:.10f} diff {abs(p95-ext['p95_nuls']):.3e}")
print(f"med {med:.10f} vs {ext['mediane_nuls']:.10f} diff {abs(med-ext['mediane_nuls']):.3e}")
print(f"pct {pct} vs {ext['pct_sous_plancher']}")
assert maxdiff==0.0 and abs(p95-ext['p95_nuls'])==0.0 and pct==ext['pct_sous_plancher']
print("VERIFICATION INDEPENDANTE OK ecart 0")
