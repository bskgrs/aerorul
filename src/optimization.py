import numpy as np

class MaintenanceOptimizer:
    """Cost-aware maintenance optimization logic."""
    
    def __init__(self, c_preventive, c_failure):
        self.c_p = c_preventive
        self.c_f = c_failure

    def expected_cost(self, t, survival_func):
        """
        Computes expected cost for a replacement interval t.
        E[C(t)] = (Cp * P(T > t) + Cf * P(T <= t)) / E[min(T, t)]
        """
        prob_survival = survival_func(t)
        prob_failure = 1 - prob_survival

        expected_life = t * prob_survival + (t/2) * prob_failure 
        
        cost = (self.c_p * prob_survival + self.c_f * prob_failure) / expected_life
        return cost

    def find_optimal_threshold(self, survival_func, time_range):
        costs = [self.expected_cost(t, survival_func) for t in time_range]
        optimal_t = time_range[np.argmin(costs)]
        return optimal_t, costs
