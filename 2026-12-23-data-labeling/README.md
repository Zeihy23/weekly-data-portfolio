# Which customer messages can a fashion store route automatically?

Weekly portfolio practice · December 23, 2026 · Data labeling

A support team needs to route tickets without losing requests that mention multiple issues. This exercise uses 20 synthetic messages with reference labels embedded in [classify.py](classify.py).

## Run the exercise

From this folder, run `python3 classify.py` with Python 3.9 or later. No packages are required. Open the generated `labels.csv` and filter the prediction column for **Review**. Each run replaces this CSV.

## Verified results

| Route | Tickets |
| --- | ---: |
| Delivery | 5 |
| Fit | 4 |
| Billing | 3 |
| Quality | 3 |
| Manual review | 5 |

The script assigns a label only when words in a message match exactly one category. It routed 15 of 20 tickets (75% coverage). All 15 agreed with the reference labels on this small, constructed sample. Performance on new messages is unknown.

Two tickets matched multiple categories. Ticket 16 mentions tracking and a refund, so routing by the first keyword could hide the billing request. Three tickets matched no category, including a request for a return label. A sensible next step is to add a Returns route and test it on fresh messages.

## Practice challenge

Add a Returns rule and include “debited” under Billing. Rerun the script and compare coverage with the baseline. Check whether tickets 16 and 17 still reach a human reviewer.
