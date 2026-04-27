from flask import Flask, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

CORS(app)

PORT = int(os.getenv("PORT", 5000))

@app.route("/")
def home():
    return jsonify({
        "message": "Backend working successfully",
        "python_version": "3.8"
    })

@app.route("/api/data")
def data():
    return jsonify([
        {
            "id": 1,
            "name": "Aman"
        },
        {
            "id": 2,
            "name": "Rahul"
        }
    ])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT)