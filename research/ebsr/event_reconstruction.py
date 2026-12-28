#!/usr/bin/env python3
"""EBSR-001: synthetic event-stream reconstruction of a moving bright edge.

The prototype creates asynchronous brightness-change events from a translating
edge, bins events into time surfaces, and estimates horizontal motion. It is a
computer-vision simulation, not a measurement of spacetime.
"""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt


def simulate(width=160, height=96, frames=120, speed_px_per_frame=0.7,
             threshold=0.12, seed=11):
    rng = np.random.default_rng(seed)
    x = np.arange(width)[None, :]
    y = np.arange(height)[:, None]
    events = []
    previous = np.zeros((height, width), dtype=float)
    for frame in range(frames):
        edge_x = 20 + speed_px_per_frame * frame
        # Smooth edge creates a controlled log-intensity transition.
        image = 0.5 + 0.45 * np.tanh((x - edge_x) / 1.5)
        image = np.broadcast_to(image, (height, width)).copy()
        image += rng.normal(0, 0.003, image.shape)
        delta = np.log(np.clip(image, 0.02, None)) - np.log(np.clip(previous, 0.02, None))
        yy, xx = np.where(np.abs(delta) >= threshold)
        for py, px in zip(yy, xx):
            events.append((frame / frames, int(px), int(py), int(np.sign(delta[py, px]))))
        previous = image
    return np.asarray(events, dtype=float)


def run(output: Path = Path("research/outputs/ebsr")) -> dict:
    output.mkdir(parents=True, exist_ok=True)
    events = simulate()
    # Reconstruct a sequence of event-count images. Events retain timestamps,
    # pixel coordinates, and polarity; bins are only a visualization layer.
    n_bins = 24
    bins = np.linspace(0, 1, n_bins + 1)
    recon = np.zeros((n_bins, 96, 160), dtype=float)
    for i in range(n_bins):
        mask = (events[:, 0] >= bins[i]) & (events[:, 0] < bins[i + 1])
        selected = events[mask]
        if len(selected):
            np.add.at(recon[i], (selected[:, 2].astype(int), selected[:, 1].astype(int)), selected[:, 3])
    estimates = []
    for image in recon:
        magnitude = np.abs(image)
        column_energy = magnitude.sum(axis=0)
        if column_energy.max() > 0:
            estimates.append(float(np.argmax(column_energy)))
        else:
            estimates.append(float("nan"))
    times = (bins[:-1] + bins[1:]) / 2
    valid = np.isfinite(estimates)
    slope, intercept = np.polyfit(times[valid], np.asarray(estimates)[valid], 1)
    # Ground-truth edge travels 0.7 px/frame across 120 frames.
    truth_start, truth_end = 20.0, 20.0 + 0.7 * 119
    estimated_start = float(intercept)
    estimated_end = float(intercept + slope)
    report = {
        "project": "DARK LIGHT EBSR-001",
        "experiment": "Synthetic translating-edge event stream",
        "data": "Synthetic simulation; no physical event-camera recording",
        "event_count": int(len(events)),
        "time_bins": n_bins,
        "ground_truth_edge_start_px": truth_start,
        "ground_truth_edge_end_px": truth_end,
        "estimated_edge_start_px": estimated_start,
        "estimated_edge_end_px": estimated_end,
        "estimated_displacement_px_over_sequence": float(slope),
        "trajectory_rmse_px": float(np.sqrt(np.mean((np.asarray(estimates)[valid] - (20.0 + 0.7 * 119 * times[valid])) ** 2))),
        "trajectory_mae_px": float(np.mean(np.abs(np.asarray(estimates)[valid] - (20.0 + 0.7 * 119 * times[valid])))),
        "interpretation": "Demonstrates that binned event activity can preserve a moving-edge trajectory in this controlled synthetic case. It does not establish performance on real event-camera data.",
        "limitations": [
            "One-dimensional constant-velocity edge, not a general scene.",
            "Synthetic contrast threshold and noise; real sensors have refractory periods, latency, mismatch, and background activity.",
            "Temporal binning discards some of the asynchronous timing information.",
            "No depth reconstruction, camera motion estimation, or physical spacetime inference."
        ]
    }
    np.savez_compressed(output / "synthetic_events.npz", events=events)
    fig, axes = plt.subplots(1, 2, figsize=(12, 4))
    axes[0].scatter(events[:, 1], events[:, 2], c=events[:, 0], s=1, cmap="viridis")
    axes[0].set(title="Synthetic asynchronous events", xlabel="x (pixels)", ylabel="y (pixels)")
    axes[1].plot(times, estimates, "o-", ms=3, label="Estimated edge")
    axes[1].plot(times, 20 + 0.7 * 119 * times, "--", label="Ground truth")
    axes[1].set(title="Trajectory reconstruction", xlabel="Normalized time", ylabel="Edge x (pixels)")
    axes[1].legend()
    fig.tight_layout()
    fig.savefig(output / "ebsr_reconstruction.png", dpi=160)
    plt.close(fig)
    (output / "ebsr_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    return report


if __name__ == "__main__":
    run()
