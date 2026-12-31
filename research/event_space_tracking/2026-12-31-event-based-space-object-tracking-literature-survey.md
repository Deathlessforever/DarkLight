# DL–EVSSA–001 — Event-Based Space Object Tracking and Pose Estimation

**DARK LIGHT research log:** 006  
**Date:** 2026-12-31  
**Status:** Literature survey and proposed software reproduction  
**Research area:** Space situational awareness · Event-based vision · Relative navigation  
**Relationship to existing work:** Extends EBSR-001 (synthetic event-stream reconstruction) and ORIENT-001 (attitude estimation). It is distinct from ORBITAL WATCH, which studies orbit propagation from public orbital elements.

## 1. Question / problem

Can asynchronous event-camera observations be used to detect, track and estimate the relative pose of a satellite-like object under rapid motion, glare and changing illumination—and can DARK LIGHT reproduce a small, measurable part of that pipeline using public data on a laptop?

The practical target is not operational collision avoidance. It is a reproducible computer-vision study: take a public event stream, estimate a target's image-plane motion or pose, and quantify the error against available ground truth.

## 2. Established knowledge and open questions

### Verified from published sources

- Event cameras report brightness-change events asynchronously, commonly represented as (timestamp, x-coordinate, y-coordinate, polarity), rather than delivering only conventional fixed-rate image frames.
- EvSat3D (IEEE Access, 15 July 2025) presents an event-camera pipeline for satellite pose estimation and 3D reconstruction. Its reported approach converts event data to frames and applies structure-from-motion; the paper reports validation using a publicly available event-based satellite dataset.
- A 2026 IEEE Transactions on Instrumentation and Measurement paper, published 26 October 2026, describes space-target detection from event streams using evolving event clusters and recursive Bayesian confidence updates. Its abstract reports laboratory experiments and field star observations.
- A NASA Technical Reports Server conference paper, acquired 13 July 2026, describes public event-camera datasets recorded with a six-degree-of-freedom robot over simulated lunar terrain and a scaled docking-tunnel model. These data are relevant to navigation algorithm development, although they are not orbital satellite observations.

### Open questions for DARK LIGHT

- How well do simple event-clustering and event-to-frame baselines perform on a selected public sequence?
- Which errors arise from event sparsity, threshold choice, motion blur in reconstructed frames, or scene illumination?
- Can a lightweight image-plane tracking baseline be reproduced before attempting full 6-DoF pose estimation?
- How transferable are results between satellite-target datasets and NASA's lunar descent/proximity datasets?

The cited papers do not establish that a low-cost laptop implementation will match their reported performance. That remains to be tested.

## 3. Evidence and source links

1. **Catalan et al., “Event Camera Datasets for Lunar Descent and Proximity Operations Trajectories,” AAS-26-677.** NASA NTRS document 20260006182. Date acquired: 13 July 2026; NASA record last modified: 3 December 2026; accessed: 31 December 2026. Describes public robot-collected event-camera datasets for simulated lunar terrain and docking-tunnel operations.  
   https://ntrs.nasa.gov/citations/20260006182

2. **“EvSat3D: Satellite Pose Estimation and 3D Reconstruction With Event Camera,” IEEE Access, vol. 13, pp. 130340–130352.** Published: 15 July 2025. DOI: 10.1109/ACCESS.2025.3589506. Describes event-to-frame conversion and structure-from-motion for event-based satellite pose estimation.  
   https://doi.org/10.1109/ACCESS.2025.3589506

3. **“Event-Based Space Target Detection Using Recursive Bayesian Inference,” IEEE Transactions on Instrumentation and Measurement, vol. 75.** Published: 26 October 2026. DOI: 10.1109/TIM.2026.3742090. Describes event-cluster evolution and recursive Bayesian confidence for space-target detection.  
   https://doi.org/10.1109/TIM.2026.3742090

4. **“Measurement Techniques for Highly Dynamic and Weak Space Targets Using Event Cameras,” Sensors 25(14), 4366.** Published: 12 July 2025. DOI: 10.3390/s25144366. Reviews event-camera methods for weak/high-dynamic space targets and star-sensor applications.  
   https://doi.org/10.3390/s25144366

5. **“Guidance navigation and control for approaching upper-stage rocket body using illumination-robust event camera,” Mechanical Engineering Journal 12(3), 24-00447.** Published online: 16 April 2025; issue publication: 2025. DOI: 10.1299/mej.24-00447. Studies event-camera-based visual servoing for a spacecraft approach scenario.  
   https://doi.org/10.1299/mej.24-00447

## 4. Practical prototype path

### Phase A — Dataset and event format audit

- Obtain one public event-based satellite sequence referenced by EvSat3D, or one NASA event-camera sequence from NTRS record 20260006182.
- Record the exact dataset identifier, download source, licence/usage terms, sensor resolution, timestamp units, polarity convention, and any ground-truth pose or trajectory fields.
- Do not assume the NASA lunar dataset contains satellite-target labels; it is a separate navigation dataset.

### Phase B — Baseline reconstruction

- Load events as timestamp, x, y, polarity.
- Generate event-count images or time surfaces over several documented temporal windows.
- Implement a simple threshold/cluster or optical-flow-style image-plane baseline.
- Plot the target trajectory and compare with supplied ground truth when available.

### Phase C — Evaluation

- Report pixel-position RMSE/MAE and tracking coverage for image-plane tracking.
- If and only if the selected dataset supplies pose ground truth, calculate rotation and translation errors using documented coordinate frames.
- Sweep temporal bin width and event thresholds; retain failure cases.
- Compare a simple baseline with the published EvSat3D pipeline conceptually. Do not claim a reproduction of EvSat3D unless its method and evaluation protocol are actually implemented.

## 5. Cost, skills and materials

**Estimated initial cost: ₹0**, assuming an existing laptop and a publicly downloadable dataset.

| Item | Estimated cost |
|---|---:|
| Existing laptop | ₹0 |
| Python, NumPy, SciPy, OpenCV, Matplotlib | ₹0 |
| Public research dataset (subject to its access terms) | ₹0 |
| Jupyter Notebook / VS Code | ₹0 |
| **Initial total** | **₹0** |

Skills: Python, array/time-series processing, basic computer vision, coordinate frames, error metrics and scientific plotting. A dedicated event camera is not required for this software-first stage.

## 6. Risks, limitations and safety

- Event-camera datasets may have different event encodings, timestamp scales and calibration conventions; verify metadata before processing.
- Event-to-frame conversion is a lossy representation and can discard temporal precision.
- Pose estimation needs camera calibration, target geometry and suitable ground truth; a 2D trajectory is not a 6-DoF pose.
- Simulated lunar-terrain data are not interchangeable with orbital satellite imagery.
- Published performance is dataset- and protocol-specific; do not compare numbers unless metrics and test splits match.
- This is an offline research exercise, not an operational space-surveillance or collision-warning system.
- No hardware or high-voltage equipment is required. Use only public datasets and respect their stated licence and attribution conditions.

## 7. Next concrete step

Download and inspect the EvSat3D paper's linked public event-based satellite dataset (or document why it cannot be accessed). Create a metadata note containing the exact sequence ID, format, calibration and ground-truth fields. Then implement one event-count image and a simple centroid/cluster trajectory baseline. The first milestone is a reproducible plot plus an explicit statement of whether ground truth is available—not a claimed pose-estimation result.

---

**Integrity statement:** This entry is a literature survey and proposed reproduction plan. DARK LIGHT has not downloaded or analysed the cited datasets in this entry, performed a physical experiment, reproduced the cited papers, or produced a new space-target detection result.