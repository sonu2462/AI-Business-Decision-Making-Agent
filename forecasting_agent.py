import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib
import numpy as np

class ForecastingAgent:
    def __init__(self, data):
        self.data = data

    def train_model(self, target_col='Sales'):
        X = np.arange(len(self.data)).reshape(-1,1)
        y = self.data[target_col].values
        model = LinearRegression()
        model.fit(X, y)
        joblib.dump(model, 'models/revenue_model.joblib')
        return model

    def predict_next(self, months_ahead=1):
        model = joblib.load('models/revenue_model.joblib')
        X_future = np.arange(len(self.data), len(self.data)+months_ahead).reshape(-1,1)
        return model.predict(X_future).tolist()
