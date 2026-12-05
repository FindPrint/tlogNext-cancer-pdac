#!/usr/bin/env python3
"""Contre-vérification indépendante §8.110 (seconde voie, hors extract_8110.py).
Relit les 201 master_results.json, parse, extrait maxsep + MC, compare à
extraction_8110.json, re-dérive les statistiques, produit la table CSV
nulls_8110_gse310252_table.csv (202 lignes)."""
import csv, json, statistics, os
PDAC="/home/hatch/workspace/runs/pdac-v6"
def path(label):
    if label=="reel": return f"{PDAC}/results_fast_v62_8109_gse310252/master_results.json"
    s=int(label[1:])
    if 9711<=s<=9720: d=f"results_fast_v62_8109_gse310252_nul_s{s}"
    elif 12001<=s<=12180: d=f"results_fast_gha_8110_gse310252_nul_s{s}"
    else: d=f"results_fast_v62_8110_gse310252_nul_s{s}"
    return f"{PDAC}/{d}/master_results.json"
def piste(s):
    return "ancien" if s<=9720 else ("github" if s<=12180 else "local")
seeds=list(range(9711,9721))+list(range(12001,12191))
labels=["reel"]+[f"s{s}" for s in seeds]
data={}; invalid=[]
for lab in labels:
    p=path(lab)
    if not os.path.isfile(p): invalid.append((lab,"MANQUANT")); continue
    try:
        j=json.load(open(p))
    except Exception as e:
        invalid.append((lab,str(e))); continue
    bc=j["run_pipeline"]["threshold_metadata"]["threshold_optimization"]["best_config"]
    m=bc["metrics"]
    mc=0.3*m["s_norm"]+0.3*m["stability"]+0.2*m["robustness"]+0.2*m["sharpness"]
    data[lab]={"maxsep":float(m["max_separation"]),"mc":mc,"seuil":bc["threshold"]}
print(f"parsés OK: {len(data)}/201 ; invalides/manquants: {invalid}")
print(f"graines uniques: {len(set(seeds))} (doublons: {len(seeds)-len(set(seeds))})")
reel=data["reel"]["maxsep"]; reel_mc=data["reel"]["mc"]
nuls={s:data[f"s{s}"]["maxsep"] for s in seeds}
vals=sorted(nuls.values())
def pctile(sorted_vals,q):  # interpolation linéaire, méthode numpy par défaut
    n=len(sorted_vals); rank=q/100*(n-1); lo=int(rank); frac=rank-lo
    return sorted_vals[lo]+frac*(sorted_vals[min(lo+1,n-1)]-sorted_vals[lo])
med=statistics.median(vals); p95=pctile(vals,95)
ecarts={s:reel-v for s,v in nuls.items()}
sous=[s for s,e in ecarts.items() if e>0.07]
pct=100*len(sous)/200
rang=1+sum(1 for v in vals if v<reel)
dmin=min(ecarts.values()); s_dmin=min(ecarts,key=ecarts.get)
above_floor=sorted(((s,nuls[s],ecarts[s]) for s in seeds if ecarts[s]<=0.07),key=lambda t:t[2])
above_reel=[(s,nuls[s]) for s in seeds if nuls[s]>=reel]
print(f"REEL maxsep={reel!r} mc={reel_mc!r} seuil={data['reel']['seuil']!r}")
print(f"NULS min={vals[0]!r} med={med!r} p95={p95!r} max={vals[-1]!r}")
print(f"pct_sous_plancher={pct} ({len(sous)}/200) rang={rang}/201 d_min={dmin!r} graine_dmin=s{s_dmin} maxsep_dmin={nuls[s_dmin]!r}")
print(f"d_med={reel-med!r} d_p95={reel-p95!r}")
print(f"au-dessus plancher (ecart<=0.07): {above_floor}")
print(f"au-dessus ou egal reel: {above_reel}")
# anciens 10
anc=sorted(nuls[s] for s in range(9711,9721))
print(f"ANCIENS10 min={anc[0]!r} med={statistics.median(anc)!r} p95={pctile(anc,95)!r} max={anc[-1]!r} pct={100*sum(1 for s in range(9711,9721) if ecarts[s]>0.07)/10} dmin={min(ecarts[s] for s in range(9711,9721))!r}")
# github vs local vs ancien
for name,ss in [("ancien",range(9711,9721)),("github",range(12001,12181)),("local",range(12181,12191))]:
    v=sorted(nuls[s] for s in ss)
    print(f"{name}: n={len(v)} min={v[0]!r} med={statistics.median(v)!r} p95={pctile(v,95)!r} max={v[-1]!r} moy={statistics.mean(v)!r} sous_plancher={sum(1 for s in ss if ecarts[s]>0.07)}/{len(v)}")
gh=sorted(nuls[s] for s in range(12001,12181))
for s in range(12181,12191):
    print(f"local s{s}: maxsep={nuls[s]!r} ecart={ecarts[s]!r} dans_plage_github={gh[0]<=nuls[s]<=gh[-1]} rang_dans_github={1+sum(1 for v in gh if v<nuls[s])}/181")
# MC nuls
mcs=sorted(data[f"s{s}"]["mc"] for s in seeds)
print(f"MC reel={reel_mc!r} nuls min={mcs[0]!r} med={statistics.median(mcs)!r} p95={pctile(mcs,95)!r} max={mcs[-1]!r} n_mc_au_dessus_reel={sum(1 for v in mcs if v>=reel_mc)}")
print("MC au-dessus reel:",[(s,data[f's{s}']['mc']) for s in seeds if data[f's{s}']['mc']>=reel_mc])
# comparaison extraction_8110.json
ext=json.load(open(f"{PDAC}/extraction_8110.json"))
diffs=[]
diffs.append(abs(ext["reel"]["maxsep"]-reel))
for s in seeds: diffs.append(abs(ext["nuls_maxsep"][f"s{s}"]-nuls[s]))
print(f"comparaison extraction_8110.json: {len(diffs)} valeurs, ecart max={max(diffs)!r}")
for k,mine in [("p95_nuls",p95),("mediane_nuls",med),("pct_sous_plancher",pct),("d_min",dmin),("rang_sur_201",rang)]:
    print(f"  {k}: extraction={ext[k]!r} independant={mine!r} diff={abs(ext[k]-mine)!r}")
print(f"verdict extraction={ext['verdict_200nuls']} verdict10={ext['verdict_10nuls_rappel']}")
# table CSV 202 lignes
with open(f"{PDAC}/nulls_8110_gse310252_table.csv","w",newline="") as f:
    w=csv.writer(f)
    w.writerow(["label","graine","piste","maxsep","mc","seuil","ecart_reel_moins_nul","sous_plancher_0.07"])
    w.writerow(["reel","","reel",repr(reel),repr(reel_mc),repr(data["reel"]["seuil"]),"",""])
    for s in seeds:
        w.writerow([f"nul_s{s}",s,piste(s),repr(nuls[s]),repr(data[f"s{s}"]["mc"]),repr(data[f"s{s}"]["seuil"]),repr(ecarts[s]),str(ecarts[s]>0.07).lower()])
print("table ecrite: nulls_8110_gse310252_table.csv")
