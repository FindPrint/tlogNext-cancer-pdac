#!/usr/bin/env python3
"""Campagne phase B v8.11.3 gelée — deux variantes séparées.

Variantes :
  agents28 : MaxT sur 28 agents calibrables (défaut du monolithe gelé).
  katz27   : MaxT sur 27 agents, Katz exclu via exclude_boundary_sensitive=True
             (fonction existante du monolithe, injectée par le driver sans
             modifier le fichier gelé ; hash du monolithe inchangé).

Protocole gelé le 6 déc. 2026 avant lancement :
  systèmes H0 white_noise, ar1_085, ar2_osc, arma11 ; n=300 ; 200 graines
  par système, graine maîtresse 42 ; 199 IAAFT ; profil full_scientific.
  Graines 0-24 = pilote de découverte de l'effet Katz (déjà mesuré ar2_osc).
  Graines 25-199 = confirmatoire. Les deux taux sont rapportés séparément,
  jamais fusionnés en un seul verdict confirmatoire.
"""
import argparse
import functools
import hashlib
import importlib.util
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
MONOLITH = HERE / "UNIVERSAL_LOG_v8.11.3_agents_monolith.py"
EXPECTED_SHA256 = "67cf9b4d17271b11cda32de00a67a9b975657a82f1ea22faf17b2197c77cacda"


def load_monolith():
    actual = hashlib.sha256(MONOLITH.read_bytes()).hexdigest()
    if actual != EXPECTED_SHA256:
        raise SystemExit(f"SHA-256 monolithe mismatch: {actual} != {EXPECTED_SHA256}")
    spec = importlib.util.spec_from_file_location("ulog_v8113_frozen", MONOLITH)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["ulog_v8113_frozen"] = mod
    spec.loader.exec_module(mod)
    return mod


def split_rates(trials, alphas=(0.01, 0.03, 0.05)):
    out = {}
    for label, subset in (
        ("pilot_seeds_0_24", [t for t in trials if t["trial_id"] < 25]),
        ("confirmatory_seeds_25_199", [t for t in trials if t["trial_id"] >= 25]),
        ("all_seeds_0_199", list(trials)),
    ):
        valid = [t for t in subset if t.get("status") == "ok" and t.get("p_maxT_global") is not None]
        out[label] = {
            "n_requested": len(subset),
            "n_valid": len(valid),
            "n_failed": len(subset) - len(valid),
            "rejections": {
                str(a): int(sum(1 for t in valid if t["p_maxT_global"] <= a)) for a in alphas
            },
            "drivers_at_alpha_0.05": [
                t.get("driver_agent") for t in valid if t["p_maxT_global"] <= 0.05
            ],
        }
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--variant", choices=["agents28", "katz27"], required=True)
    ap.add_argument("--systems", default="white_noise,ar1_085,ar2_osc,arma11")
    ap.add_argument("--n-seeds", type=int, default=200)
    ap.add_argument("--n-surrogates", type=int, default=199)
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    mod = load_monolith()
    if args.variant == "katz27":
        orig = mod.compute_maxT_global_pvalue
        mod.compute_maxT_global_pvalue = functools.partial(
            orig, exclude_boundary_sensitive=True
        )

    systems = tuple(s.strip() for s in args.systems.split(",") if s.strip())
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    cal = mod.validate_maxT_calibration(
        n_seeds=args.n_seeds,
        n_surrogates=args.n_surrogates,
        alpha_levels=(0.01, 0.03, 0.05),
        n_points=300,
        seed=42,
        systems=systems,
        n_workers=args.workers,
        checkpoint_dir=str(out / "checkpoints"),
        tau_strategy="fixed",
        surrogate_mode="iaaft",
        profile="full_scientific",
    )
    exp = mod.export_calibration_parquet(cal, out / "export")
    report = {
        "campaign": "phaseB_h0_v8.11.3",
        "variant": args.variant,
        "systems": list(systems),
        "n_seeds": args.n_seeds,
        "n_surrogates": args.n_surrogates,
        "n_points": 300,
        "master_seed": 42,
        "profile": "full_scientific",
        "monolith_sha256": EXPECTED_SHA256,
        "driver_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "code_sha256": cal["code_sha256"],
        "env_fingerprint": cal["env_fingerprint"],
        "n_resumed_from_checkpoint": cal["n_resumed_from_checkpoint"],
        "n_retried_from_checkpoint": cal.get("n_retried_from_checkpoint"),
        "elapsed_seconds": round(time.time() - t0, 2),
        "export_status": exp.get("status"),
        "export_format": exp.get("format"),
        "summary": {
            sn: {str(a): info for a, info in lvls.items()}
            for sn, lvls in cal["summary"].items()
        },
        "split_rates": {
            sn: split_rates([t for t in cal["trials"] if t["system"] == sn])
            for sn in systems
        },
    }
    (out / f"report_{args.variant}.json").write_text(
        json.dumps(mod._strict_json(report), indent=2, allow_nan=False), encoding="utf-8"
    )
    print(json.dumps(mod._strict_json(report), indent=2, allow_nan=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
