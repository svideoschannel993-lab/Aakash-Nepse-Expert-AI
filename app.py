from flask import Flask, render_template, request, jsonify
from core.engine import analyze_stock

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/analyze', methods=['POST'])
def analyze():
    data = request.json
    symbol = data['stock']
    return jsonify(analyze_stock(symbol))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
