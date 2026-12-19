#!/usr/bin/env python3
"""Vérification indépendante de l'archive §8.123 (relecture complète, code séparé du constructeur)."""
import hashlib
import json
import os
import time
import zipfile

OUT = "/home/hatch/workspace/runs/pdac-v6/archive_8123"
EXTRACTION = "/home/hatch/workspace/runs/pdac-v6/extraction_8123.json"
LOG = os.path.join(OUT, "verify_independent.log")
HARD_CAP = 110 * 1024 * 1024


def log(m):
    line = f"{time.strftime('%Y-%m-%dT%H:%M:%S%z')} {m}"
    print(line, flush=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def canon(rotation, paire, ctrl, seed):
    d = f"results_fast_v62_8123_r{rotation}_{paire}_rot_{ctrl}"
    if seed is not None:
        d += f"_nul_s{seed}"
    return f"{d}/master_results.json"


def main():
    ext = json.load(open(EXTRACTION, encoding="utf-8"))
    expected = {}
    for rk, rv in ext["rotations"].items():
        r = rv["rotation"]
        expected[canon(r, rv["paire"], rv["controle"].lower(), None)] = rv["reel"]["maxsep"]
        for k, v in rv["nuls_maxsep"].items():
            expected[canon(r, rv["paire"], rv["controle"].lower(), int(k[1:]))] = v
    assert len(expected) == 2412, len(expected)

    sums = {}
    for line in open(os.path.join(OUT, "SHA256SUMS.txt"), encoding="utf-8"):
        sha, fn = line.split()
        sums[fn] = sha
    parts = sorted(f for f in os.listdir(OUT) if f.startswith("pdac-8123-checkpoints-part") and f.endswith(".zip"))
    assert sorted(sums) == parts, (sorted(sums), parts)
    log(f"parties: {len(parts)}")

    seen = {}
    problems = []
    total_entries = 0
    for fn in parts:
        p = os.path.join(OUT, fn)
        size = os.path.getsize(p)
        if size > HARD_CAP:
            problems.append(f"{fn}: taille {size} > plafond")
        h = hashlib.sha256()
        with open(p, "rb") as f:
            for ch in iter(lambda: f.read(1024 * 1024), b""):
                h.update(ch)
        if h.hexdigest() != sums[fn]:
            problems.append(f"{fn}: SHA partie != SHA256SUMS.txt")
        with zipfile.ZipFile(p) as zf:
            names = zf.namelist()
            total_entries += len(names)
            if names.count("MANIFEST_SHA256.txt") != 1:
                problems.append(f"{fn}: manifeste x{names.count('MANIFEST_SHA256.txt')}")
                continue
            manifest = {}
            order = []
            for line in zf.read("MANIFEST_SHA256.txt").decode("utf-8").splitlines():
                sha, path = line.split("  ", 1)
                manifest[path] = sha
                order.append(path)
            if order != sorted(order):
                problems.append(f"{fn}: manifeste non trié")
            data_names = [n for n in names if n != "MANIFEST_SHA256.txt"]
            if sorted(data_names) != sorted(manifest):
                problems.append(f"{fn}: entrées != manifeste")
            for n in data_names:
                if n in seen:
                    problems.append(f"doublon inter-parties: {n} ({seen[n]} et {fn})")
                seen[n] = fn
                data = zf.read(n)
                if hashlib.sha256(data).hexdigest() != manifest[n]:
                    problems.append(f"{fn} {n}: SHA != manifeste")
                d = json.loads(data)
                score = d["run_pipeline"]["threshold_metadata"]["threshold_optimization"]["best_config"]["metrics"]["max_separation"]
                if n not in expected:
                    problems.append(f"{n}: absent de extraction_8123.json")
                elif score != expected[n]:
                    problems.append(f"{n}: score {score} != extraction {expected[n]}")
        log(f"{fn}: relu, cumul fichiers {len(seen)}, problèmes {len(problems)}")

    missing = sorted(set(expected) - set(seen))
    extra = sorted(set(seen) - set(expected))
    if missing:
        problems.append(f"manquants vs extraction: {len(missing)} {missing[:10]}")
    if extra:
        problems.append(f"en trop vs extraction: {len(extra)} {extra[:10]}")
    result = {
        "date": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "n_parties": len(parts),
        "n_fichiers_archive": len(seen),
        "n_entrees_zip_total": total_entries,
        "n_attendus_extraction": len(expected),
        "manquants": len(missing),
        "en_trop": len(extra),
        "n_problemes": len(problems),
        "problemes": problems[:50],
        "ecart_0": len(problems) == 0 and len(seen) == 2412,
    }
    json.dump(result, open(os.path.join(OUT, "verify_independent.json"), "w", encoding="utf-8"),
              indent=1, ensure_ascii=False)
    log(f"=== VERIFICATION INDEPENDANTE: fichiers {len(seen)}/2412, entrées zip {total_entries} "
        f"(2412 + {len(parts)} manifestes), problèmes {len(problems)}, écart 0: {result['ecart_0']} ===")
    if problems:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
