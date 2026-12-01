from prometheus_client import Counter
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST
from flask import Response
import os
from flask import Flask, jsonify, request

app = Flask(__name__)

REQUEST_COUNT = Counter(
    "http_requests_total",
    "Total HTTP requests",
    ["method", "endpoint"]
)

@app.route("/health")
def health():
	REQUEST_COUNT.labels(method="GET", endpoint="/health").inc()
	return jsonify({"status": "ok"}), 200

@app.route("/metrics")
def metrics():
	return Response(
		generate_latest(),
		mimetype=CONTENT_TYPE_LATEST
	)

if __name__ == "__main__":
	app.run(host="0.0.0.0", port =5000)
