# CME-TRACK 001 — Estimating Coronal Mass Ejection Arrival at Earth

**DARK LIGHT literature survey / research log**  
**Date:** 2026-12-31  
**Status:** Literature survey and computational project proposal. No CME prediction was generated in this run and no forecast skill is claimed.

## 1. Research question

Can a lightweight implementation of the drag-based model (DBM), combined with an ensemble of uncertain input parameters, produce a useful range of possible CME arrival times at Earth?

The project is about understanding the physics, reproducing a published model class and evaluating uncertainty. It is not an operational warning system.

## 2. Established science

A coronal mass ejection (CME) is a large eruption of magnetised plasma from the Sun. As it travels through interplanetary space, its speed is affected by interaction with the ambient solar wind.

The drag-based model approximates the dominant interaction as a drag force that tends to reduce the speed difference between the CME and the background solar wind. In the simplest radial, constant-parameter form:

```text
dR/dt = v
dv/dt = -gamma * (v - w) * abs(v - w)
```

where:
- R is the CME leading-edge heliocentric distance;
- v is its radial speed;
- w is the assumed constant ambient solar-wind speed;
- gamma is a drag parameter.

If the CME is faster than the solar wind, the model decelerates it; if slower, it accelerates toward the wind speed. With specified initial distance, speed, solar-wind speed and drag parameter, the model estimates transit time, arrival time and impact speed.

NASA's Community Coordinated Modeling Center (CCMC) maintains a production DBM tool. Its documented assumptions include constant drag parameter and asymptotic solar-wind speed, a two-dimensional ecliptic-plane treatment and symmetric CME geometry. The advanced option adds a cone-geometry representation.

## 3. Evidence and sources

1. **NASA CCMC — Drag-Based Model (DBM), production model page.**  
   https://ccmc.gsfc.nasa.gov/models/DBM~cdbm_201510/  
   Model description, assumptions, inputs and outputs. Page last updated 2026-08-08; accessed 2026-12-31.

2. **Vršnak et al. (2013), “Propagation of Interplanetary Coronal Mass Ejections: The Drag-Based Model,” Solar Physics 285, 295–315.**  
   https://doi.org/10.1007/s11207-012-0035-4  
   Foundational description of the drag-based propagation model.

3. **Dumbović et al. (2018), “The Drag-Based Ensemble Model (DBEM) for Coronal Mass Ejection Propagation,” The Astrophysical Journal 854, 180.**  
   https://doi.org/10.3847/1538-4357/aaaa66  
   Demonstrates ensemble runs using uncertainty ranges in input values to obtain distributions of arrival times and speeds. In that paper's evaluated sample, DBEM reported mean error −9.7 hours, MAE 14.3 hours and RMSE 16.7 hours; the comparison ENLIL sample reported MAE 12.8 hours and RMSE 14.4 hours. These are study-specific results, not guaranteed performance for a new implementation.

4. **NASA CCMC — DONKI system and API.**  
   https://ccmc.gsfc.nasa.gov/tools/DONKI/  
   Public space-weather event records and API access, including CME and CME-analysis information. Accessed 2026-12-31.

5. **NASA CCMC — Earth CME Scoreboard.**  
   https://ccmc.gsfc.nasa.gov/scoreboards/cme/earth/  
   Community-submitted CME arrival predictions, observed arrival records and API access. The scoreboard is useful for historical evaluation, but entries can differ in model type, event definition and confidence.

6. **Kay et al. (2024), “Updating Measures of CME Arrival Time Errors,” Space Weather 22.**  
   https://doi.org/10.1029/2024SW003951  
   The full scoreboard dataset analysed in the paper contained 1,702 predictions. Across the full set of submitted methods, the reported MAE was 13.2 hours and standard deviation 17.4 hours. This is an aggregate across different models, not a DBM-only benchmark; the paper also discusses large outliers and event-definition differences.

7. **NOAA SWPC — Solar Wind data and display changes, 30 June 2026.**  
   https://swpc-drupal.woc.noaa.gov/news/solar-wind-data-and-display-changes  
   NOAA states that operational DSCOVR ingest was stopped and the new SOLAR-1 data became the primary solar-wind source, with ACE as backup. Do not assume DSCOVR is still the current operational source for post-June-2026 events.

8. **NOAA NCEI — DSCOVR archive.**  
   https://www.ncei.noaa.gov/products/deep-space-climate-observatory-dscovr  
   Historical DSCOVR products remain available for retrospective research; the archive page describes magnetic-field and plasma products and their use.

## 4. What remains unknown / testable

The literature does not tell us how accurately a new student implementation will perform. The following must be measured:

- How sensitive are predicted arrival times to uncertainty in CME initial speed, launch time, solar-wind speed and drag parameter?
- Does a Monte Carlo ensemble produce calibrated uncertainty ranges on a selected historical sample?
- How do predictions compare with observed arrival times recorded by the CCMC scoreboard?
- How much error comes from simplified propagation physics versus uncertainty in the reconstructed CME inputs?
- How should glancing encounters, non-arrivals and ambiguous shock/ejecta arrival definitions be treated?

A prediction interval must not be presented as a confidence interval unless its calibration is tested on independent events.

## 5. Proposed DARK LIGHT prototype

**Working title:** CME-TRACK 001 — Drag-Based Arrival Ensemble.

Phase 1 is a laptop-only Python project:

1. Select a small set of historical Earth-directed CMEs with documented input parameters and observed arrival records.
2. Retrieve candidate CME metadata from NASA DONKI and compare with the CCMC Earth CME Scoreboard record. Preserve event identifiers and source timestamps.
3. Implement the one-dimensional constant-parameter DBM equations and compare a test case against the official CCMC DBM tool using identical inputs.
4. Sample plausible ranges for initial CME speed, solar-wind speed and drag parameter. Record the source or rationale for every range; do not invent precision.
5. Run an ensemble and plot the distribution of predicted arrival times and impact speeds.
6. Compare the central prediction and interval with the observed arrival time. Report signed error, absolute error, MAE, median absolute error and interval coverage across multiple events.
7. Keep a strict separation between model output, observed arrival time and any interpretation.

**First milestone:** reproduce one documented CCMC DBM case numerically, then run a small ensemble around its inputs. Only after that should the project move to a historical validation sample.

## 6. Budget and required skills

| Item | Estimated incremental cost |
|---|---:|
| Existing laptop | ₹0 |
| Python | ₹0 |
| NumPy / SciPy | ₹0 |
| Pandas | ₹0 |
| Matplotlib | ₹0 |
| Public NASA/CCMC/NOAA web data | ₹0 |
| **Phase 1 total** | **₹0** |

Skills: Python, ordinary differential equations, numerical integration, probability and sampling, data cleaning, time handling, plotting, and basic heliophysics.

No RTL-SDR, telescope, rocket hardware or paid API is required.

## 7. Risks, limitations and safety

- The simplest DBM assumes a stationary, isotropic solar wind and constant drag parameter. Real solar-wind structure is more complex.
- A two-dimensional ecliptic-plane and symmetric-CME approximation can miss deflection, deformation, non-radial propagation and flank encounters.
- CME launch speed and geometry reconstructed from coronagraph observations can be uncertain; those uncertainties propagate into arrival-time estimates.
- Different catalogues may define arrival as the shock, sheath or ejecta/flux-rope leading edge. Do not compare unlike definitions without documenting the mismatch.
- Historical model performance from a paper cannot be transferred directly to a new code or event sample.
- NOAA changed its operational solar-wind source in June 2026. For retrospective DSCOVR work, use the archive; for newer events, inspect the active provider and product metadata.
- This is an offline analysis project. It requires no direct solar observation, radio transmission or hazardous physical experiment.

## 8. Next concrete step

Implement the DBM equations in a short Python script and validate one documented input case against NASA CCMC's production DBM tool. Record the exact input parameters, tool version, predicted arrival time and numerical difference. Do not proceed to ensemble claims until the single-case reproduction is understood.

## 9. Scientific integrity statement

This entry is a literature survey and project design. DARK LIGHT has not run a CME forecast in this research run, has not improved operational forecasting and has not made a new space-weather discovery. Any future performance claim must be based on versioned inputs, a documented multi-event sample, independent observed arrival records and uncertainty evaluation.
