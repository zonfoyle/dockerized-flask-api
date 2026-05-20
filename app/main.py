from flask import Flask, jsonify
import os
import logging

app = Flask(__name__)

logging.basicConfig(level=logging.INFO)

APP_NAME = os.getenv("APP_NAME", "Dockerized Flask API")
ENVIRONMENT = os.getenv("ENVIRONMENT", "local")


@app.route("/")
def home():
    app.logger.info("Home endpoint was requested")
    return jsonify({
        "message": "Hello from Zonique's Dockerized Flask API",
        "app": APP_NAME,
        "environment": ENVIRONMENT
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)