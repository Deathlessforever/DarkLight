# DL / 008 — SEP-BENCH 001
## Reproducible benchmarking of solar energetic-particle event forecasts

**Research log:** 2027-01-02  
**Status:** Literature survey and proposed software benchmark  
**Programme connection:** SPACE SENTINEL 001; extends the earlier public GOES proton-data direction from plotting observations toward evaluating forecast skill.

### 1. Question

Can a solo researcher reproduce a transparent baseline for predicting whether the GOES >10 MeV proton flux will exceed the operational 10 pfu threshold in the following 24 hours, using a published multi-source dataset—and evaluate it without temporal leakage or misleading accuracy claims?

### 2. Established knowledge

**Verified from primary sources**

- The peer-reviewed SEP-PRISM Data descriptor (Scientific Data, published 19 October 2026) describes a harmonised dataset for 24-hour-ahead SEP forecasting. It integrates flare records, active-region magnetic parameters, CME catalogues, GOES soft-X-ray measurements and historical proton flux.
- The paper reports 14,464 labelled samples covering 3 February 1986 to 10 September 2025, with 650 positive operational SEP cases. The target is an event where GOES >10 MeV proton flux exceeds 10 pfu in the subsequent 24-hour window.
- SEPNET is a multi-task deep-learning approach for SEP forecasting. Its paper was first published 21 May 2026 in the Journal of Heliophysics. NASA CCMC's SEPNET model page was updated 1 January 2027 and describes a probability forecast for SEP >10 pfu at Earth in the next 24 hours, using preceding-24-hour SHARP magnetic parameters and flare information.
- A related open-access Scientific Reports paper, published 11 August 2026, describes real-time forecasting of SEP event occurrence and proton flux using multi-source solar observations and multi-task deep learning.

**Open questions for an independent reproduction**

- Can a simple, transparent baseline achieve useful out-of-time discrimination and calibrated probabilities on the released dataset?
- How sensitive are results to the chronological split, event prevalence, missing data and active-region/flare feature availability?
- Do performance metrics remain useful across different solar-cycle intervals?
- Can the benchmark reproduce published splits and definitions exactly? This must be checked against the dataset documentation before comparison.

### 3. Evidence and sources

1. Yu et al., “A multi-source dataset for solar energetic particle forecasting,” *Scientific Data*, published **19 October 2026**. Dataset description, coverage and sample counts: https://www.nature.com/articles/s41597-026-08552-x
2. Yu et al., “Solar Energetic Particle Forecasting With Multi-Task Deep Learning: SEPNET,” *Journal of Heliophysics*, first published **21 May 2026**, DOI 10.1029/2026JH001247: https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2026JH001247
3. NASA CCMC, SEPNET model record, page last updated **1 January 2027**: https://ccmc.gsfc.nasa.gov/models/SEPNET~1/
4. Yu et al., “Realtime forecasting of solar energetic particle event and proton flux using multi-source solar observations and multi-task deep learning,” *Scientific Reports*, published **11 August 2026**: https://www.nature.com/articles/s41598-026-66110-2
5. NASA CCMC, S3EP-AC model record, last updated **10 November 2026**, describing an all-clear forecasting approach: https://ccmc.gsfc.nasa.gov/models/S3EP-AC~0.1/

Accessed for this survey on **2 January 2027**.

### 4. Proposed prototype path

Build a reproducible notebook, not an operational warning service.

1. Obtain SEP-PRISM Data from the paper's linked data repository and read its schema, licence, target definition and any prescribed splits.
2. Audit timestamps, feature availability, missingness, duplicate event windows and class prevalence. Preserve a provenance manifest with source version and retrieval date.
3. Implement a majority-class reference and a regularised logistic-regression baseline. If appropriate, add a small tree-based model as a second comparison.
4. Use strictly chronological training, validation and test periods. Ensure all predictors are available at forecast issue time; never allow future-window values into features or preprocessing.
5. Report confusion matrix, precision, recall, F1, precision-recall AUC, ROC AUC, Brier score and probability calibration. Because positives are rare, do not use accuracy alone.
6. Compare results across time periods and document uncertainty. Reproduce the paper's protocol before making any comparison with published results.
7. Only after a verified retrospective benchmark should a separate live-data ingestion experiment be considered. Do not issue public alerts or safety advice.

### 5. Cost, skills and materials

**Estimated initial cost: ₹0** using an existing laptop and free software. The dataset may be large; storage and memory requirements must be checked before download.

- Python 3
- pandas, NumPy, scikit-learn, Matplotlib
- Jupyter Notebook
- Basic statistics, binary classification, time-series validation and data provenance
- Public dataset and paper documentation

No hardware purchase is required. No money has been spent.

### 6. Risks and limitations

- Only 650 positives are reported among 14,464 samples; class imbalance can make naive accuracy misleading.
- Random train/test splitting can leak temporal information and overstate forecast performance.
- Historical data coverage, instruments, catalogues and event definitions can change over decades.
- A retrospective benchmark is not proof of operational forecast skill.
- Model probabilities require calibration and uncertainty analysis; a score is not a deterministic prediction.
- SEP forecasts are safety-relevant. This student prototype must not be used for spacecraft, aviation or crew decisions.
- Do not download or train on data until its licence, file size and documentation are checked.

### 7. Next concrete step

Inspect the SEP-PRISM dataset repository and its data dictionary. Record the exact feature columns, time-window construction, licence, file size and any official split. Then create a data-audit notebook before fitting any model.

### Research integrity statement

This entry is a literature survey and proposed benchmark. DARK LIGHT has not downloaded or analysed the dataset, trained a model, reproduced SEPNET, measured forecast skill or generated an operational forecast. All sample counts and model descriptions above are attributed to the cited publications and NASA CCMC record.
