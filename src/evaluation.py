import numpy as np
from sklearn.metrics import mean_squared_error
from lifelines.utils import concordance_index

def evaluate_regression(y_true, y_pred):
    rmse = np.sqrt(mean_squared_error(y_true, y_pred))
    return {"rmse": rmse}

def evaluate_survival(event_times, predicted_scores, event_observed):
    c_index = concordance_index(event_times, predicted_scores, event_observed)
    return {"c_index": c_index}
