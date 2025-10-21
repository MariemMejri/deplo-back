# 1. Create these files in your project root:


# app.py (your main file)
from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return jsonify({"message": "API is running"})

@app.route('/api/data')
def get_data():
    return jsonify({"data": [1, 2, 3]})

if __name__ == '__main__':
    app.run(debug=True)