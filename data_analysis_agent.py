import pandas as pd

class DataAnalysisAgent:
    def __init__(self, data):
        self.data = data

    def get_summary(self):
        return self.data.describe()

    def get_trends(self):
        trends = {}
        for col in self.data.columns[1:]:
            trends[col] = self.data[col].tolist()
        return trends
