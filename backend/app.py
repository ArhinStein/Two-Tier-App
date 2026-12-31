"""A small Flask API that the frontend calls through Nginx."""

from flask import Flask, jsonify, request

MAX_NAME_LENGTH = 50

app = Flask(__name__)


@app.get("/api/health")
def health():
    """Report that the backend is running."""
    return jsonify(status="ok")


@app.get("/api/hello")
def hello():
    """Greet the person named in the query string."""
    name = request.args.get("name", "").strip() or "stranger"
    if len(name) > MAX_NAME_LENGTH:
        message = f"Name must be {MAX_NAME_LENGTH} characters or fewer."
        return jsonify(error=message), 400
    return jsonify(message=f"Hello, {name}! Greetings from the backend.")
