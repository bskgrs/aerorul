# AeroRUL

Exploratory survival analysis of civil turbofan-engine degradation using NASA C-MAPSS simulation data. The project investigates remaining useful life (RUL) and includes a proof-of-concept cost-aware maintenance threshold.

## Methods and scope
- Load C-MAPSS FD001 and compute RUL from each engine's final observed cycle.
- Kaplan–Meier survival estimator in the example pipeline.
- Cox proportional hazards and Weibull AFT estimators provided as reusable model wrappers; not fitted by the example pipeline.
- Supporting regression and concordance evaluation functions, with a simplified preventive/failure cost comparison.

## Run locally
1. Install dependencies: `pip install -r requirements.txt`.
2. Get the authorized NASA dataset from the [NASA data catalogue](https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data) and place train_FD001.txt, test_FD001.txt, RUL_FD001.txt in data/.
3. From the repository root, run `python -m experiments.run_pipeline`. The original script generates a survival plot in results/.

## Research limitations
The example computes row-level RUL durations, treating observed rows as events. Observations from the same engine are dependent; this is not a validated engine-level survival estimator or operational maintenance policy. The cost denominator uses a simplified lifetime approximation. Engine-level train/test separation and validation, censoring treatment, and independently verified calibration remain future work. No new full-data reproduction or formal test suite is claimed here.

This source-only snapshot intentionally excludes third-party data, generated plots, model artifacts and local workspace files.
