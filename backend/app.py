from flask import Flask, jsonify
import socket

app = Flask(__name__)

@app.get("/healthz")
def healthz():
    return "ok", 200

@app.get("/")
def index():
    return jsonify(
        service="backend",
        host=socket.gethostname()
    ), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
