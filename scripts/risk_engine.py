import sys
from rules.scam_rules import check_rules

def calculate_risk(text):
    base_score = 0
    reasons = []
    highlights = []

    rule_score, rule_reasons, rule_highlights = check_rules(text)

    base_score += rule_score
    reasons.extend(rule_reasons)
    highlights.extend(rule_highlights)

    if base_score > 100:
        base_score = 100

    return base_score, reasons, highlights

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python risk_engine.py \"message text\"")
        sys.exit(1)

    input_text = sys.argv[1]

    score, reasons, highlights = calculate_risk(input_text)

    print("\nRISK SCORE:", score, "/100\n")
    print("Reasons:")
    for r in reasons:
        print("-", r)

    print("\nHighlighted words:")
    print(", ".join(set(highlights)))
