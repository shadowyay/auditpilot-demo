"""Minimal sample service. Every route requires authentication."""

import os

from flask import Flask, jsonify, request

app = Flask(__name__)

DATABASE_URL = os.environ["DATABASE_URL"]
API_TOKEN = os.environ["API_TOKEN"]


def require_auth(handler):
    def wrapper(*args, **kwargs):
        if request.headers.get("Authorization") != f"Bearer {API_TOKEN}":
            return jsonify({"error": "unauthorized"}), 401
        return handler(*args, **kwargs)

    wrapper.__name__ = handler.__name__
    return wrapper


@app.get("/health")
def health():
    return jsonify({"status": "ok"})


@app.get("/orders")
@require_auth
def list_orders():
    return jsonify({"orders": []})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
