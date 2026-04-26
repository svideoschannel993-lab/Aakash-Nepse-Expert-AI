import numpy as np
from sklearn.linear_model import LinearRegression

class LSTMPredictor:

    def train(self, prices):
        self.prices = prices

    def predict_next(self, prices):
        X = np.array(range(len(prices))).reshape(-1,1)
        y = np.array(prices)

        model = LinearRegression()
        model.fit(X,y)

        return float(model.predict([[len(prices)+1]])[0])
