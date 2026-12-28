#!/usr/bin/env python3
"""EXO-SCAN 001: reproducible screening of public TESS light curves.

This is a candidate-screening tool, not a planet confirmation pipeline.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
import lightkurve as lk


def analyse(target: str, author: str, min_period: float, max_period: float,
            outdir: Path) -> dict:
    outdir.mkdir(parents=True, exist_ok=True)
    search = lk.search_lightcurve(target, mission="TESS", author=author)
    if len(search) == 0:
        raise RuntimeError(f"No TESS light-curve products found for {target!r} (author={author}).")
    collection = search.download_all()
    if collection is None or len(collection) == 0:
        raise RuntimeError("MAST search returned products, but none could be downloaded.")

    curves = []
    product_ids = []
    for lc in collection:
        try:
            clean = lc.remove_nans().remove_outliers(sigma=5)
            if len(clean.time) > 100:
                curves.append(clean)
                product_ids.append({
                    "mission": str(clean.meta.get("MISSION", "TESS")),
                    "sector": str(clean.meta.get("SECTOR", "unknown")),
                    "author": str(clean.meta.get("AUTHOR", author)),
                    "product": str(clean.meta.get("DATAURI", "not-provided")),
                    "cadences": int(len(clean.time)),
                })
        except Exception as exc:
            print(f"Skipping one product: {exc}")
    if not curves:
        raise RuntimeError("No usable light curves remained after NaN/outlier filtering.")

    stitched = lk.LightCurveCollection(curves).stitch()
    normalized = stitched.normalize()
    # Flattening removes slow trends; window is intentionally configurable in code
    # and should be sensitivity-tested before interpreting a candidate.
    flat = normalized.flatten(window_length=401, break_tolerance=5)
    period_grid = np.linspace(min_period, max_period, 10000)
    bls = flat.to_periodogram(method="bls", period=period_grid,
                              frequency_factor=500)
    best = bls.period_at_max_power
    duration = bls.duration_at_max_power
    transit_time = bls.transit_time_at_max_power
    depth = bls.depth_at_max_power

    fig, axes = plt.subplots(3, 1, figsize=(12, 10))
    axes[0].plot(stitched.time.value, stitched.flux, ".", ms=1, alpha=.6)
    axes[0].set(title=f"{target}: stitched TESS light curve", xlabel="Time (BTJD)", ylabel="Flux")
    axes[1].plot(flat.time.value, flat.flux, ".", ms=1, alpha=.6)
    axes[1].set(title="Normalized and detrended light curve", xlabel="Time (BTJD)", ylabel="Relative flux")
    axes[2].plot(bls.period.value, bls.power.value, lw=1)
    axes[2].axvline(best.value, ls="--", label=f"Best period: {best.value:.6f} d")
    axes[2].set(title="Box Least Squares periodogram", xlabel="Period (days)", ylabel="BLS power")
    axes[2].legend()
    fig.tight_layout()
    plot_path = outdir / "exo_scan_diagnostic.png"
    fig.savefig(plot_path, dpi=160)
    plt.close(fig)

    result = {
        "project": "DARK LIGHT EXO-SCAN 001",
        "target": target,
        "mission": "TESS",
        "search_author": author,
        "products": product_ids,
        "method": "remove NaNs; 5-sigma outlier removal; stitch; normalize; flatten(window_length=401); Box Least Squares period search",
        "period_days": float(best.value),
        "duration_hours": float(duration.to_value("hour")),
        "transit_epoch_btjd": float(transit_time.value),
        "depth_fraction": float(depth.value),
        "depth_ppm": float(depth.value * 1e6),
        "diagnostic_plot": str(plot_path),
        "interpretation": "Transit-like periodic signal only. Not a confirmed planet. Check odd/even events, secondary eclipses, centroid shifts, contamination, data-quality flags, sector consistency, and independent catalogues before any astrophysical claim.",
        "limitations": [
            "BLS can identify periodic box-shaped signals but cannot by itself distinguish planets from eclipsing binaries or instrumental artefacts.",
            "Flattening choices can suppress or distort long-duration signals; repeat with multiple window lengths.",
            "The stitched light curve may combine sectors with different systematics.",
            "This pipeline does not perform a full pixel-level vetting or statistical validation."
        ],
    }
    report = outdir / "exo_scan_report.json"
    report.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", default="Pi Mensae", help="Target name or TIC identifier")
    parser.add_argument("--author", default="SPOC", help="MAST pipeline author, e.g. SPOC or QLP")
    parser.add_argument("--min-period", type=float, default=0.5)
    parser.add_argument("--max-period", type=float, default=20.0)
    parser.add_argument("--output", type=Path, default=Path("research/outputs/exo_scan"))
    args = parser.parse_args()
    if args.min_period <= 0 or args.max_period <= args.min_period:
        parser.error("Require 0 < min-period < max-period.")
    analyse(args.target, args.author, args.min_period, args.max_period, args.output)


if __name__ == "__main__":
    main()
