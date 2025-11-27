import pandas as pd
from health_utils import summary_stats, t_test, ci_mean_95

class Health_Analyzer:
    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()

    def summary(self, cols):
        """
        Sammanfattar medelvärde/median/min/max för de kolumner som väljs i hälsostudien.
        """
        return summary_stats(self.df, cols)
    
    def smoker_ttest(self):
        """
        Räknar ut t-värde och p-värde för rökare vs icke rökare
        """
        bp_smoker = self.df.loc[self.df["smoker"] == "Yes", "systolic_bp"]
        bp_non_smoker = self.df.loc[self.df["smoker"] == "No", "systolic_bp"]

        return t_test(bp_smoker, bp_non_smoker)
    
    def ci_95(self, x):
        """
        Räknar ut 95% konfidensintervall 
        """
        return ci_mean_95(x)
    