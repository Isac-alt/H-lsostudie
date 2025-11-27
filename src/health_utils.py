import numpy as np
import pandas as pd
from scipy import stats


def summary_stats(df, cols):
    """
    Sammanfattar medelvärde/median/min/max för de kolumner som väljs i hälsostudien.
    """
    values = df[list(cols)]

    mean_values = values.mean()
    median_values = values.median()
    min_values = values.min()
    max_values = values.max()

    summary_values = pd.DataFrame({
    "mean": mean_values,
    "median": median_values,
    "min": min_values,
    "max": max_values
    })

    return summary_values


def ci_mean_95(x):
    """
    Räknar 95%-igt konfidensintervall för medelvärde
    """
    x = pd.to_numeric(x, errors="coerce")
    n = x.count()
    x_mean = x.mean()

    std = np.std(x, ddof=1)
    se = std / np.sqrt(n)
    z_crit = 1.96

    half_width = z_crit * se
    lo, hi = x_mean - half_width, x_mean + half_width

    return x_mean, lo, hi

def t_test(smoker, non_smoker):
    """
    Räknar ut t-värde och p-värde 
    """
    t_stat, p_val = stats.ttest_ind(smoker, non_smoker, equal_var=False, alternative="greater")
    return t_stat, p_val
