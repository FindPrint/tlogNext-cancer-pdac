#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""UNIVERSAL_LOG v8.11.3 — Confirmatory Phase B & S_reorg Campaign Driver (Colab / GitHub Actions).

Executes pre-registered calibration arms on the frozen UNIVERSAL_LOG_v8.11.3_agents_monolith.py
with per-trial atomic checkpoints, automatic resume, exact SHA-256 provenance verification,
and Parquet/CSV + JSON reporting.

Examples:
  # Phase B H0 (full 4 systems, or sharded per system on GitHub Actions):
  python run_phaseB_v8_11_3.py --monolith UNIVERSAL_LOG_v8.11.3_agents_monolith.py \
      --arm phaseB_h0 --systems white_noise --workers 2 --out ./results_phaseB

  # Phase B Size arm (n=100, n=800):
  python run_phaseB_v8_11_3.py --monolith UNIVERSAL_LOG_v8.11.3_agents_monolith.py \
      --arm phaseB_size --workers 2 --out ./results_phaseB_size

  # Power arm H1 (lorenz63, henon, garch11):
  python run_phaseB_v8_11_3.py --monolith UNIVERSAL_LOG_v8.11.3_agents_monolith.py \
      --arm power_h1 --workers 2 --out ./results_power_h1

  # S_reorg confirmatory arm (H0, H1, H2b):
  python run_phaseB_v8_11_3.py --monolith UNIVERSAL_LOG_v8.11.3_agents_monolith.py \
      --arm s_reorg_confirm --n-seeds 50 --n-surrogates 199 --workers 2 --out ./results_s_reorg
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import sys
import time
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List, Sequence

import numpy as np


def _load_monolith(monolith_path: Path) -> Any:
    spec = importlib.util.spec_from_file_location("ulog_frozen", str(monolith_path))
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Unable to load monolith from {monolith_path}")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["ulog_frozen"] = mod
    spec.loader.exec_module(mod)
    return mod


def _s_reorg_worker(task: Dict[str, Any]) -> Dict[str, Any]:
    for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
        os.environ[k] = "1"
    mod = sys.modules.get("ulog_frozen") or _load_monolith(Path(task["monolith"]))
    t0 = time.perf_counter()
    seed_i = int(task["seed"])
    bench = str(task["bench"])
    n_pts = int(task["n_points"])
    n_surr = int(task["n_surrogates"])

    bm = mod.generate_reorg_benchmark_signals(n=n_pts, seed=seed_i)
    sig, mid, desc = bm[bench]
    res = mod.test_collective_reorganization_s_reorg(
        sig,
        mid,
        n_surrogates=n_surr,
        alpha=0.03,
        n_windows_per_side=10,
        window_len=max(35, min(80, mid // 2)),
        seed=seed_i + 1000,
        tau_strategy=str(task["tau_strategy"]),
        surrogate_mode="iaaft",
    )
    df_p = res["reorganization_pairs_df"]
    ok_p = df_p[df_p["status"] == "ok"]
    rj = {}
    for ag in sorted(set(ok_p["agent_a"]).union(set(ok_p["agent_b"]))):
        sub = ok_p[(ok_p["agent_a"] == ag) | (ok_p["agent_b"] == ag)]
        if len(sub) > 0:
            rj[ag] = float(np.mean(np.square(sub["delta_rho_post_minus_pre"].to_numpy(dtype=float))))
    top_ag = max(rj.items(), key=lambda kv: kv[1])[0] if rj else None
    return {
        "bench": bench,
        "desc": desc,
        "seed": seed_i,
        "n_points": n_pts,
        "n_surrogates": n_surr,
        "status": res["status"],
        "S_reorg_adaptive_support": res["S_reorg_adaptive_support"],
        "p_value_adaptive": res["p_value_adaptive"],
        "S_reorg_common_support": res["S_reorg_common_support"],
        "p_value_common": res["p_value_common"],
        "n_pairs_observed": res["n_pairs_observed"],
        "n_pairs_common": res["n_pairs_common"],
        "top_Rj_agent": top_ag,
        "elapsed_seconds": round(time.perf_counter() - t0, 3),
        "provenance_hash": task["provenance_hash"],
    }


def run_maxt_arm(
    mod: Any,
    *,
    arm_name: str,
    systems: Sequence[str],
    n_seeds: int,
    n_surrogates: int,
    n_points: int,
    seed: int,
    workers: int,
    profile: str,
    tau_strategy: str,
    out_dir: Path,
) -> Dict[str, Any]:
    t0 = time.perf_counter()
    ckpt_dir = out_dir / "checkpoints" / f"{arm_name}_n{n_points}"
    cal = mod.validate_maxT_calibration(
        n_seeds=n_seeds,
        n_surrogates=n_surrogates,
        alpha_levels=(0.01, 0.03, 0.05),
        n_points=n_points,
        seed=seed,
        systems=systems,
        n_workers=workers,
        checkpoint_dir=ckpt_dir,
        tau_strategy=tau_strategy,
        surrogate_mode="iaaft",
        profile=profile,
    )
    exp = mod.export_calibration_parquet(cal, out_dir / "export" / f"{arm_name}_n{n_points}")
    report = {
        "arm": arm_name,
        "n_points": n_points,
        "elapsed_seconds": round(time.perf_counter() - t0, 2),
        "version": cal["version"],
        "profile": cal["profile"],
        "code_sha256": cal["code_sha256"],
        "env_fingerprint": cal["env_fingerprint"],
        "n_resumed_from_checkpoint": cal["n_resumed_from_checkpoint"],
        "summary": cal["summary"],
        "export_status": exp.get("status"),
        "export_format": exp.get("format"),
    }
    rep_path = out_dir / f"report_{arm_name}_n{n_points}.json"
    rep_path.write_text(json.dumps(mod._strict_json(report), indent=2), encoding="utf-8")
    return report


def run_s_reorg_arm(
    mod: Any,
    monolith_path: Path,
    *,
    benches: Sequence[str],
    n_seeds: int,
    n_surrogates: int,
    n_points: int,
    master_seed: int,
    workers: int,
    tau_strategy: str,
    out_dir: Path,
) -> Dict[str, Any]:
    t0 = time.perf_counter()
    ckpt_dir = out_dir / "checkpoints" / "s_reorg_confirm"
    ckpt_dir.mkdir(parents=True, exist_ok=True)
    code_h = hashlib.sha256(monolith_path.read_bytes()).hexdigest()

    seeds = [master_seed + i * 17 for i in range(n_seeds)]
    tasks: List[Dict[str, Any]] = []
    loaded: Dict[tuple[str, int], Dict[str, Any]] = {}
    for b in benches:
        for s in seeds:
            prov = hashlib.sha256(f"{code_h}|{b}|{s}|{n_points}|{n_surrogates}|{tau_strategy}".encode("utf-8")).hexdigest()
            f_ck = ckpt_dir / f"{b}__seed_{s:05d}.json"
            if f_ck.exists():
                try:
                    saved = json.loads(f_ck.read_text(encoding="utf-8"))
                    if saved.get("provenance_hash") == prov and saved.get("status") == "ok":
                        loaded[(b, s)] = saved
                        continue
                except Exception:
                    pass
            tasks.append({
                "monolith": str(monolith_path.resolve()),
                "bench": b,
                "seed": s,
                "n_points": n_points,
                "n_surrogates": n_surrogates,
                "tau_strategy": tau_strategy,
                "provenance_hash": prov,
            })

    def _save(rec: Dict[str, Any]) -> None:
        f_tgt = ckpt_dir / f"{rec['bench']}__seed_{int(rec['seed']):05d}.json"
        f_tmp = ckpt_dir / f".{rec['bench']}__seed_{int(rec['seed']):05d}.{os.getpid()}.tmp"
        f_tmp.write_text(json.dumps(mod._strict_json(rec), indent=2), encoding="utf-8")
        os.replace(f_tmp, f_tgt)

    if workers > 1 and len(tasks) > 1:
        with ProcessPoolExecutor(max_workers=workers) as pool:
            futs = [pool.submit(_s_reorg_worker, t) for t in tasks]
            for fut in as_completed(futs):
                rec = fut.result()
                _save(rec)
                loaded[(rec["bench"], int(rec["seed"]))] = rec
    else:
        for t in tasks:
            rec = _s_reorg_worker(t)
            _save(rec)
            loaded[(rec["bench"], int(rec["seed"]))] = rec

    summary: Dict[str, Any] = {}
    for b in benches:
        sub = [loaded[(b, s)] for s in seeds]
        p_c = [r["p_value_common"] for r in sub if r.get("p_value_common") is not None]
        s_c = [r["S_reorg_common_support"] for r in sub if r.get("S_reorg_common_support") is not None]
        summary[b] = {
            "n_seeds": len(sub),
            "rej_common_0.03": sum(1 for p in p_c if p <= 0.03),
            "rej_common_0.05": sum(1 for p in p_c if p <= 0.05),
            "rate_common_0.03": float(sum(1 for p in p_c if p <= 0.03) / max(len(p_c), 1)),
            "median_S_common": float(np.median(s_c)) if s_c else None,
            "median_p_common": float(np.median(p_c)) if p_c else None,
            "top_Rj_agents": dict(Counter(r["top_Rj_agent"] for r in sub).most_common(5)),
        }

    report = {
        "arm": "s_reorg_confirm",
        "elapsed_seconds": round(time.perf_counter() - t0, 2),
        "code_sha256": code_h,
        "n_points": n_points,
        "n_seeds": n_seeds,
        "n_surrogates": n_surrogates,
        "summary": summary,
    }
    (out_dir / "report_s_reorg_confirm.json").write_text(json.dumps(mod._strict_json(report), indent=2), encoding="utf-8")
    return report


def main() -> int:
    ap = argparse.ArgumentParser(description="UNIVERSAL_LOG v8.11.3 Phase B & S_reorg Campaign Driver")
    ap.add_argument("--monolith", type=str, required=True, help="Path to frozen UNIVERSAL_LOG_v8.11.3_agents_monolith.py")
    ap.add_argument("--arm", choices=["phaseA", "phaseB_h0", "phaseB_size", "power_h1", "s_reorg_confirm"], required=True)
    ap.add_argument("--systems", type=str, default=None, help="Optional comma-separated override of systems/benches (for GitHub Actions sharding).")
    ap.add_argument("--n-seeds", type=int, default=None, help="Override seed count per system.")
    ap.add_argument("--n-surrogates", type=int, default=None, help="Override surrogate count.")
    ap.add_argument("--workers", type=int, default=2, help="Parallel worker processes (default: 2).")
    ap.add_argument("--seed", type=int, default=42, help="Master seed (default: 42).")
    ap.add_argument("--tau-strategy", choices=["fixed", "acf", "ami"], default="fixed")
    ap.add_argument("--out", type=str, default="./campaign_results_v8_11_3", help="Output directory.")
    ap.add_argument("--expected-sha256", type=str, default=None, help="Optional expected SHA-256 of monolith to enforce freeze.")
    args = ap.parse_args()

    monolith_path = Path(args.monolith)
    actual_sha = hashlib.sha256(monolith_path.read_bytes()).hexdigest()
    if args.expected_sha256 and actual_sha != args.expected_sha256:
        raise SystemExit(f"SHA-256 mismatch: expected {args.expected_sha256}, got {actual_sha}")

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    mod = _load_monolith(monolith_path)
    custom_sys = tuple(s.strip() for s in args.systems.split(",") if s.strip()) if args.systems else None

    if args.arm == "phaseA":
        rep = run_maxt_arm(
            mod, arm_name="phaseA", systems=custom_sys or ("white_noise", "ar1_085"),
            n_seeds=args.n_seeds or 30, n_surrogates=args.n_surrogates or 99, n_points=300,
            seed=args.seed, workers=args.workers, profile="fast_exploration",
            tau_strategy=args.tau_strategy, out_dir=out_dir,
        )
    elif args.arm == "phaseB_h0":
        rep = run_maxt_arm(
            mod, arm_name="phaseB_h0", systems=custom_sys or ("white_noise", "ar1_085", "ar2_osc", "arma11"),
            n_seeds=args.n_seeds or 200, n_surrogates=args.n_surrogates or 199, n_points=300,
            seed=args.seed, workers=args.workers, profile="full_scientific",
            tau_strategy=args.tau_strategy, out_dir=out_dir,
        )
    elif args.arm == "phaseB_size":
        reps = []
        for n_sz in (100, 800):
            reps.append(run_maxt_arm(
                mod, arm_name="phaseB_size", systems=custom_sys or ("white_noise", "ar1_085"),
                n_seeds=args.n_seeds or 50, n_surrogates=args.n_surrogates or 199, n_points=n_sz,
                seed=args.seed, workers=args.workers, profile="full_scientific",
                tau_strategy=args.tau_strategy, out_dir=out_dir,
            ))
        rep = {"arm": "phaseB_size", "runs": reps}
    elif args.arm == "power_h1":
        rep = run_maxt_arm(
            mod, arm_name="power_h1", systems=custom_sys or ("lorenz63", "henon", "garch11"),
            n_seeds=args.n_seeds or 50, n_surrogates=args.n_surrogates or 199, n_points=300,
            seed=args.seed, workers=args.workers, profile="full_scientific",
            tau_strategy=args.tau_strategy, out_dir=out_dir,
        )
    else:
        rep = run_s_reorg_arm(
            mod, monolith_path,
            benches=custom_sys or ("H0_stationary_ar1", "H1_marginal_shift", "H2b_same_marginal_iaaft"),
            n_seeds=args.n_seeds or 50, n_surrogates=args.n_surrogates or 199, n_points=300,
            master_seed=args.seed, workers=args.workers, tau_strategy=args.tau_strategy, out_dir=out_dir,
        )

    print(json.dumps(mod._strict_json(rep), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())