from flask import Flask, request, jsonify, render_template
import pickle
from rules.scam_rules import check_rules

app = Flask(__name__)

# Load model
with open("model/phish_model.pkl", "rb") as f:
    model, vectorizer = pickle.load(f)

@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")

@app.route("/analyze_web", methods=["POST"])
def analyze_web():
    text = request.form.get("text")

    if not text:
        return render_template("index.html", result=None)

    rule_score, reasons, highlights = check_rules(text)

    X = vectorizer.transform([text])
    prediction = model.predict(X)[0]

    result = {
        "prediction": prediction,
        "risk_score": min(rule_score, 100),
        "reasons": reasons,
        "highlights": list(set(highlights))
    }

    return render_template("index.html", result=result)

# API endpoint (keep this for terminal testing)
@app.route("/analyze", methods=["POST"])
def analyze_api():
    data = request.get_json()

    if not data or "text" not in data:
        return jsonify({"error": "No text provided"}), 400

    text = data["text"]

    rule_score, reasons, highlights = check_rules(text)
    X = vectorizer.transform([text])
    prediction = model.predict(X)[0]

    return jsonify({
        "prediction": prediction,
        "risk_score": min(rule_score, 100),
        "reasons": reasons,
        "highlights": list(set(highlights))
    })

if __name__ == "__main__":
    app.run(debug=True)
