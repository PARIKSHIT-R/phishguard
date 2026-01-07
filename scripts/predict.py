import argparse
import pickle
from rules.scam_rules import check_rules

MODEL_PATH = "model/phish_model.pkl"

def load_model():
    try:
        with open(MODEL_PATH, "rb") as f:
            return pickle.load(f)
    except FileNotFoundError:
        print("Model not found. Train the model first.")
        exit(1)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--text", required=True, help="Message text to analyze")
    args = parser.parse_args()

    text = args.text

    # Rule-based risk
    rule_score, reasons, highlights = check_rules(text)

    # ML prediction (optional signal)
    model, vectorizer = load_model()
    X = vectorizer.transform([text])
    prediction = model.predict(X)[0]

    print("\nML Prediction:", prediction)
    print("Risk Score:", min(rule_score, 100), "/100")

    print("\nReasons:")
    for r in reasons:
        print("-", r)

    print("\nHighlighted words:")
    print(", ".join(set(highlights)))

if __name__ == "__main__":
    main()
