#!/usr/bin/env python3
"""Compute the council outlook, coverage and band per skills/scoring.

Usage:
  python3 scripts/score.py --base-rate 0.30 --drivers drivers.json [--k 1.5] [--band-extra 6] [--neutral-prior]
  python3 scripts/score.py --base-rate 0.30 --drivers '[{"key":"a","weight":50,"score":7,"assessed":true,"corroborated":true}, ...]'

drivers: a JSON list (inline or a file path) of objects with
  key, weight (sums to 100), score (0-10),
  assessed (bool, default true), corroborated (bool: at least one Corroborated or T1 finding).
--band-extra: band additions from the T3 / auditor / open-gap lines of step 4 (the script adds
  the unassessed-driver and neutral-prior lines itself).

Prints JSON: driver_index, outlook, band, coverage, and the one-line arithmetic for the assessment.
"""
import argparse
import json
import math
import os
import sys


def logit(p: float) -> float:
    return math.log(p / (1 - p))


def sigmoid(x: float) -> float:
    return 1 / (1 + math.exp(-x))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--base-rate", type=float, required=True, help="0-1, or 0-100")
    ap.add_argument("--drivers", required=True, help="JSON list, or a path to a JSON file")
    ap.add_argument("--k", type=float, default=1.5)
    ap.add_argument("--band-extra", type=int, default=0)
    ap.add_argument("--neutral-prior", action="store_true", help="the base rate is a 50%% neutral prior")
    a = ap.parse_args()

    base = a.base_rate / 100 if a.base_rate > 1 else a.base_rate
    if not 0 < base < 1:
        print("base rate must be between 0 and 1 (exclusive)", file=sys.stderr)
        return 1
    raw = open(a.drivers).read() if os.path.exists(a.drivers) else a.drivers
    drivers = json.loads(raw)
    total_w = sum(d["weight"] for d in drivers)
    if total_w != 100:
        print(f"warning: driver weights sum to {total_w}, not 100; normalizing", file=sys.stderr)

    index = sum(d["weight"] * d["score"] for d in drivers) / total_w * 10
    outlook = sigmoid(logit(base) + a.k * (index - 50) / 50) * 100
    outlook = max(2, min(98, round(outlook)))

    coverage = sum(d["weight"] for d in drivers if d.get("assessed", True) and d.get("corroborated", False))
    coverage = round(coverage / total_w * 100)
    unassessed = sum(1 for d in drivers if not d.get("assessed", True))
    band = 5 + a.band_extra + min(12, 3 * unassessed) + (5 if a.neutral_prior else 0)
    band = min(25, band)

    line = f"base {round(base * 100)}% · driver index {round(index)} · outlook {outlook}% ±{band} · coverage {coverage}%"
    print(json.dumps({"driver_index": round(index, 1), "outlook": outlook, "band": band,
                      "coverage": coverage, "unassessed_drivers": unassessed, "line": line}, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
