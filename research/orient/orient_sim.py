#!/usr/bin/env python3
"""ORIENT-001: synthetic spacecraft attitude determination with TRIAD."""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
from scipy.spatial.transform import Rotation


def triad(reference_vectors: np.ndarray, measured_body_vectors: np.ndarray) -> np.ndarray:
    """Return rotation matrix mapping body-frame vectors into reference frame."""
    def basis(v):
        t1 = v[0] / np.linalg.norm(v[0])
        cross = np.cross(v[0], v[1])
        if np.linalg.norm(cross) < 1e-10:
            raise ValueError("Reference vectors must not be parallel.")
        t2 = cross / np.linalg.norm(cross)
        t3 = np.cross(t1, t2)
        return np.column_stack((t1, t2, t3))
    ref_basis = basis(reference_vectors)
    body_basis = basis(measured_body_vectors)
    return ref_basis @ body_basis.T


def angular_error_deg(estimate: np.ndarray, truth: np.ndarray) -> float:
    delta = estimate @ truth.T
    cosine = np.clip((np.trace(delta) - 1.0) / 2.0, -1.0, 1.0)
    return float(np.degrees(np.arccos(cosine)))


def run(seed: int = 7, noise_deg: float = 0.25, trials: int = 1000,
        output: Path = Path("research/outputs/orient")) -> dict:
    rng = np.random.default_rng(seed)
    output.mkdir(parents=True, exist_ok=True)
    reference = np.array([[1.0, 0.0, 0.0], [0.0, 0.0, 1.0]])
    errors = []
    for _ in range(trials):
        truth = Rotation.random(random_state=rng).as_matrix()
        body = (truth.T @ reference.T).T
        noisy = body + rng.normal(0.0, np.radians(noise_deg), body.shape)
        noisy /= np.linalg.norm(noisy, axis=1)[:, None]
        estimate = triad(reference, noisy)
        errors.append(angular_error_deg(estimate, truth))
    report = {
        "project": "DARK LIGHT ORIENT-001",
        "experiment": "TRIAD attitude estimate using two non-parallel reference vectors",
        "data": "Synthetic; no spacecraft telemetry or flight hardware",
        "random_seed": seed,
        "trials": trials,
        "assumed_vector_noise_sigma_deg": noise_deg,
        "mean_attitude_error_deg": float(np.mean(errors)),
        "median_attitude_error_deg": float(np.median(errors)),
        "p95_attitude_error_deg": float(np.percentile(errors, 95)),
        "max_attitude_error_deg": float(np.max(errors)),
        "limitations": [
            "Ideal reference directions; no ephemeris or geomagnetic-field errors.",
            "No gyro propagation, bias estimation, sensor outages, or spacecraft dynamics.",
            "TRIAD is a deterministic two-vector estimator, not a complete ADCS.",
            "The reported values are a synthetic Monte Carlo demonstration and depend on the stated noise model."
        ],
    }
    (output / "orient_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    return report


if __name__ == "__main__":
    run()
