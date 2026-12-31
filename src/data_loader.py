import pandas as pd
import numpy as np
import os

class CMAPSSLoader:
    """Loader for NASA C-MAPSS Turbofan Engine Degradation Dataset."""
    
    def __init__(self, data_path='data/'):
        self.data_path = data_path
        self.columns = ['unit_nr', 'time_cycles', 'os_1', 'os_2', 'os_3'] + [f's_{i}' for i in range(1, 22)]

    def load_set(self, set_name='FD001'):
        """Loads train, test, and RUL files for a specific subset."""
        train_df = pd.read_csv(os.path.join(self.data_path, f'train_{set_name}.txt'), sep='\s+', header=None, names=self.columns)
        test_df = pd.read_csv(os.path.join(self.data_path, f'test_{set_name}.txt'), sep='\s+', header=None, names=self.columns)
        rul_df = pd.read_csv(os.path.join(self.data_path, f'RUL_{set_name}.txt'), sep='\s+', header=None, names=['RUL'])
        return train_df, test_df, rul_df

def compute_rul(df):
    """Computes the remaining useful life for each row in the training set."""
    max_cycles = df.groupby('unit_nr')['time_cycles'].max().reset_index()
    max_cycles.columns = ['unit_nr', 'max_cycles']
    df = df.merge(max_cycles, on='unit_nr')
    df['RUL'] = df['max_cycles'] - df['time_cycles']
    return df.drop('max_cycles', axis=1)
