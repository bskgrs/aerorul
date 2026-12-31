from lifelines import KaplanMeierFitter, CoxPHFitter, WeibullAFTFitter
import pandas as pd

class SurvivalEstimator:
    """Wrapper for survival analysis models."""
    
    def __init__(self):
        self.kmf = KaplanMeierFitter()
        self.cph = CoxPHFitter()
        self.aft = WeibullAFTFitter()

    def fit_km(self, durations, event_observed):
        self.kmf.fit(durations, event_observed=event_observed)
        return self.kmf

    def fit_cox(self, df, duration_col, event_col):
        self.cph.fit(df, duration_col=duration_col, event_col=event_col)
        return self.cph

    def fit_weibull(self, df, duration_col, event_col):
        self.aft.fit(df, duration_col=duration_col, event_col=event_col)
        return self.aft

    def predict_survival_function(self, model, X):
        return model.predict_survival_function(X)
