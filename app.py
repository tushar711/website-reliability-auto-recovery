
from flask import Flask, render_template, jsonify
from datetime import datetime

app = Flask(__name__)

# Homepage
@app.route("/")
def home():
    return render_template("index.html")


# Health check endpoint
@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "Website Reliability Monitor",
        "timestamp": datetime.now().isoformat()
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
