"""Run with Python 3.9+ to export a feedback review queue and audit report."""
import csv
import re
from collections import Counter
from pathlib import Path

# Synthetic fashion store tickets with independently specified reference labels.
TICKETS = [
    ("My parcel is late", "Delivery"),
    ("Tracking stopped updating", "Delivery"),
    ("The courier went to the wrong address", "Delivery"),
    ("My package is missing", "Delivery"),
    ("Where is my delivery?", "Delivery"),
    ("The blazer is too tight", "Fit"),
    ("Can I exchange for a larger size?", "Fit"),
    ("The trousers are too long", "Fit"),
    ("These sleeves are short", "Fit"),
    ("I was charged twice", "Billing"),
    ("My refund is overdue", "Billing"),
    ("The payment failed", "Billing"),
    ("The zipper broke", "Quality"),
    ("There is a stain on the skirt", "Quality"),
    ("The seam is coming apart", "Quality"),
    ("Tracking says delivered but I need a refund", "Billing"),
    ("The wrong size arrived with a broken zipper", "Quality"),
    ("My card was debited twice", "Billing"),
    ("The hem unravelled after one wash", "Quality"),
    ("My return label never arrived", "Returns"),
]
RULES = {
    "Delivery": "parcel tracking courier package delivery",
    "Fit": "size tight long short",
    "Billing": "charged refund payment",
    "Quality": "zipper stain seam",
}


def classify(message):
    words = set(re.findall(r"[a-z]+", message.lower()))
    matches = [label for label, terms in RULES.items() if words.intersection(terms.split())]
    if len(matches) == 1:
        return matches[0], "single match"
    return "Review", "multiple matches" if matches else "no match"


def main():
    counts = Counter()
    correct = 0
    with Path("labels.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["id", "message", "reference", "prediction", "reason"])
        for ticket, (message, reference) in enumerate(TICKETS, 1):
            prediction, reason = classify(message)
            writer.writerow([ticket, message, reference, prediction, reason])
            counts[prediction] += 1
            correct += prediction == reference
    labeled = len(TICKETS) - counts["Review"]
    print(f"Coverage: {labeled}/{len(TICKETS)}")
    print(f"Correct automatic labels: {correct}/{labeled}")
    for category in [*RULES, "Review"]:
        print(f"{category}: {counts[category]}")


if __name__ == "__main__":
    main()
