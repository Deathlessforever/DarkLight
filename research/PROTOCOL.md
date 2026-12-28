# DARK LIGHT Research Protocol — v1.0

**Date:** 2026-12-28  
**Purpose:** Define how the three initial research tracks will produce reproducible, reviewable evidence.

## EXO-SCAN 001 — TESS transit-like signal screening

**Hypothesis under test:** A public TESS light curve may contain a periodic flux-dip pattern consistent with a transit model.

**Inputs:** Target name/TIC, MAST product identifiers, TESS sector, pipeline author, cadence, quality flags, flux and uncertainty columns.

**Procedure:** Search MAST; record all returned product metadata; download the chosen products; remove NaNs and flagged/outlier cadences; stitch sectors only after checking offsets; normalize; detrend with at least two window lengths; run Box Least Squares over a predeclared period range; save the light curve, periodogram and JSON report.

**Validation:** Re-run on individual sectors; compare SAP/PDCSAP where appropriate; inspect odd/even transit depths and secondary eclipses; inspect target pixel/centroid diagnostics; compare against TOI/TCE and known-planet catalogues; test whether the signal survives reasonable detrending changes.

**Primary output:** Candidate table with period, epoch, duration, depth, S/N or detection statistic, product identifiers, quality cuts, and vetting status.

**Falsification / rejection:** Signal disappears under reasonable preprocessing, is tied to known systematics/data gaps, shows eclipsing-binary morphology, or is inconsistent between sectors.

**Current status:** Pipeline implementation prepared. No DARK LIGHT candidate is reported until it has been run and independently checked.

## ORIENT-001 — Two-vector attitude determination

**Hypothesis under test:** Given two non-parallel known reference vectors and corresponding noisy body-frame observations, TRIAD can recover the rigid-body attitude within an error distribution determined by measurement noise and vector geometry.

**Inputs:** Truth attitude, reference vectors, sensor-noise model, random seed.

**Procedure:** Generate random rotations; transform reference vectors into body coordinates; inject controlled angular noise; estimate attitude using TRIAD; calculate geodesic rotation error; repeat Monte Carlo trials.

**Validation:** Test zero-noise recovery, parallel-vector rejection, reproducibility under a fixed seed, and error sensitivity to noise and vector separation. Future extension: compare TRIAD with QUEST and an EKF including gyro bias.

**Current status:** Synthetic estimator experiment. Not flight hardware or flight performance.

## EBSR-001 — Event stream motion reconstruction

**Hypothesis under test:** For a controlled translating brightness edge, asynchronous pixel events retain sufficient spatial-temporal information to estimate the edge trajectory.

**Inputs:** Synthetic log-intensity sequence, contrast threshold, noise, event timestamps, coordinates and polarity.

**Procedure:** Generate events when per-pixel log intensity changes exceed a threshold; preserve events as (t, x, y, polarity); form temporal event-count images; estimate edge location per bin; fit trajectory.

**Validation:** Compare estimated trajectory with known simulation ground truth; sweep speed, threshold, noise, and bin width; report failures and sensitivity. Next stage: use a documented public event-camera dataset and compare with its ground-truth motion.

**Current status:** Synthetic computer-vision demonstration. The word “spacetime” is exploratory project branding; no claim of measuring spacetime geometry or discovering new physical laws.

## Reporting standard

Every experiment must include:
- date, code version/commit, software versions and random seed;
- source and exact identifiers for external datasets;
- preprocessing choices and excluded observations;
- quantitative metrics and uncertainty where appropriate;
- negative results and failure cases;
- a clear distinction between literature findings, simulation output, and real observational evidence.

No claim of discovery, validation, or peer review is made without evidence supporting that exact claim.
