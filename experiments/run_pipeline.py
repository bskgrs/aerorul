from src.data_loader import CMAPSSLoader, compute_rul
from src.survival_models import SurvivalEstimator
from src.optimization import MaintenanceOptimizer
import matplotlib.pyplot as plt
import numpy as np
import os

def run_experiment():
    print("Starting Aviation RUL Survival Analysis Pipeline...")

    np.random.seed(42)
    os.makedirs("results", exist_ok=True)

    loader = CMAPSSLoader(data_path="data/")
    train_df, _, _ = loader.load_set(set_name="FD001")

    train_df = compute_rul(train_df)

    durations = train_df["RUL"].values.astype(float)
    events = np.ones_like(durations)

    estimator = SurvivalEstimator()
    kmf = estimator.fit_km(durations, events)

    print("Kaplan-Meier Fit Complete.")
    print(f"Median Survival Time: {kmf.median_survival_time_:.2f} cycles")

    optimizer = MaintenanceOptimizer(c_preventive=1000, c_failure=5000)

    time_grid = np.arange(1, int(np.max(durations)) + 1)
    optimal_t, costs = optimizer.find_optimal_threshold(
        kmf.survival_function_at_times,
        time_grid
    )

    print(f"Optimal Maintenance Threshold: {optimal_t} cycles")
    print("Results will be saved to results/")

    plt.figure(figsize=(10, 6))
    kmf.plot_survival_function()
    plt.title("CMAPSS FD001 - Turbofan Engine Survival Probability")
    plt.xlabel("Cycle")
    plt.ylabel("Survival Probability")
    plt.savefig("results/survival_curve.png", dpi=150, bbox_inches="tight")
    plt.close()

    print("Saved: results/survival_curve.png")
    print("Aviation Survival Analysis tamamlandı.")

if __name__ == "__main__":
    run_experiment()