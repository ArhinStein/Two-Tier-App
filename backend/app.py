# app.py - a very small Python backend using Flask.
# It exposes two endpoints that the frontend calls:
#   GET /api/health          -> {"status": "OK"}
#   GET /api/hello?name=Ama  -> {"message": "Hello, Ama! Greetings from the Python backend."}

from flask import Flask, jsonify, request

app = Flask(__name__)


@app.route("/api/health")
def health():
    # Simple check so we know the backend is alive
    return jsonify({"status": "OK - backend is running"})


@app.route("/api/hello")
def hello():
    # Read ?name=... from the URL. Use "stranger" if nothing was sent.
    name = request.args.get("name", "stranger")
    return jsonify({"message": f"Hello, {name}! Greetings from the Python backend."})


if __name__ == "__main__":
    # host="0.0.0.0" is REQUIRED inside Docker.
    # If you use "127.0.0.1", the app only listens inside its own container
    # and Nginx (in the other container) can't reach it.
    app.run(host="0.0.0.0", port=5000)

