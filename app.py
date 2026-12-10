
from flask import Flask, jsonify

app = Flask(__name__)


def add(a, b):
    return a + b


def greet(name):
    return f"Hello, {name}!"


@app.route("/")
def home():
    return """
    <h1>Jenkins CI/CD Project</h1>
    <h2>Application deployed successfully!</h2>
    <p>Python + Flask + Docker + Jenkins</p>
    <p>2 + 3 = 5</p>
    """


@app.route("/health")
def health():
    return jsonify({
        "status": "OK",
        "application": "Jenkins CI/CD Demo"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
