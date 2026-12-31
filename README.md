# AeroRUL — Aircraft Engine Survival Analysis

**How can statistical lifetime models describe simulated civil turbofan degradation and inform exploratory maintenance reasoning?**  
AeroRUL is a source-only research prototype using NASA C-MAPSS run-to-failure simulation data, remaining useful life (RUL) calculation and exploratory survival modelling.

![Civil engine lifetime-analysis workflow](docs/overview.svg)

## The modelling question

C-MAPSS contains engine-unit trajectories over operational cycles. The source computes residual lifetime as the unit's final observed cycle minus its current cycle, then demonstrates a Kaplan–Meier estimate.

| Concept | Meaning in this project |
|---|---|
| Remaining Useful Life (RUL) | Cycles remaining until a unit's observed final cycle |
| Survival function | Probability of duration exceeding a specified time under a model and its assumptions |
| Kaplan–Meier | Empirical survival estimator used by the example pipeline |
| Cox proportional hazards | Model wrapper available in the source; not fitted in the pipeline |
| Weibull AFT | Additional model wrapper; not fitted in the pipeline |
| Maintenance cost | Simplified exploratory preventive-versus-failure cost comparison |

The example is exploratory. It feeds **row-level RUL durations** from repeated engine observations into Kaplan–Meier while treating the durations as observed events. This does not establish a validated engine-level survival distribution.

## What is implemented

| Path | Role |
|---|---|
| `src/data_loader.py` | Parse FD001 train, test and RUL files; calculate row-level RUL |
| `src/survival_models.py` | Kaplan–Meier, Cox PH and Weibull AFT model wrappers |
| `src/optimization.py` | Simplified cost comparison over candidate maintenance thresholds |
| `src/evaluation.py` | RMSE and concordance-index helper functions |
| `experiments/run_pipeline.py` | Example FD001 KM fit, cost exploration and survival-curve generation |
| `data/README.md` | Expected local data files and official source |
| `requirements.txt` | Python dependencies |

## Reproduce locally

1. Install requirements:
   ```bash
   python -m pip install -r requirements.txt
   ```
2. Obtain the official [NASA C-MAPSS Jet Engine Simulated Data](https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data) and provide `train_FD001.txt`, `test_FD001.txt` and `RUL_FD001.txt` under `data/`.
3. From the repository root:
   ```bash
   python -m experiments.run_pipeline
   ```

The example prints a Kaplan–Meier median and simplified maintenance threshold, then writes a locally generated survival plot to `results/`. Raw data, prior generated plots and model artifacts are intentionally not published.

## Limitations and future validation

| Issue | Required improvement before operational use |
|---|---|
| Within-engine dependence | Use the engine as the analysis/validation unit; avoid treating repeated rows as independent |
| Event/censoring formulation | Define physically meaningful failure time, censoring and observation process |
| Cost approximation | Replace the simplified expected-life denominator with a justified lifetime calculation |
| Generalization | Fit and compare alternatives, separate training and validation by engine, and assess calibration |

No full-data rerun, formal automated test suite or validated operational maintenance threshold is claimed in this public source snapshot. This research code is not a safety-certified predictor and should not guide actual aircraft maintenance decisions.
