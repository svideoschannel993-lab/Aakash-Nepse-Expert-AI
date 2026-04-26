from core.nepse_live import NepseLive
from core.lstm_model import LSTMPredictor
import random

live = NepseLive()
lstm = LSTMPredictor()

def analyze_stock(symbol):
    data = live.fetch_live_price(symbol)
    price = data.get('ltp')

    history = [random.randint(800,1200) for _ in range(50)]

    try:
        lstm.train(history)
        prediction = lstm.predict_next(history)
    except:
        prediction = None

    signal = 'HOLD'
    if prediction and price:
        signal = 'BUY' if prediction > price else 'SELL'

    return {
        'symbol': symbol,
        'ltp': price,
        'ml_prediction': prediction,
        'signal': signal,
        'source': data.get('source')
    }
