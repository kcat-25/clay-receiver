from flask import Flask, request, jsonify
import logging

app = Flask(__name__)

# Optional: log to console
logging.basicConfig(level=logging.INFO)

@app.route("/clay-webhook", methods=["POST"])
def clay_webhook():
    data = request.json
    app.logger.info("Received from Clay: %s", data)

    # 👉 Here is where you will later process & save the data
    # For now we just acknowledge
    return jsonify({"status": "ok"}), 200

@app.route("/", methods=["GET"])
def healthcheck():
    return "Clay receiver is running", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
