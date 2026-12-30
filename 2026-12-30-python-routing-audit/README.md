# Which support tickets still need a person?
**Week 3 · Python analytics · Zainab Abdulsalam**

A retailer wants to reduce manual routing without sending customer complaints to the wrong team. I audited 20 example messages from the Week 2 customer feedback classification project.

## What the headline number hides

The rules routed 15 of 20 tickets automatically. All 15 matched their reference labels, but the system routed only 3 of 5 billing tickets and 3 of 5 quality tickets. Together these categories accounted for **4 of the 5 manual reviews**. The only returns ticket also needed review.

| Why the rules paused | Tickets | Suggested action |
| --- | --- | --- |
| No matching phrase | 18, 19, 20 | Test phrases such as “debited twice”, “hem unravelled” and “return label” |
| Competing categories | 16, 17 | Keep human review for mixed issues until routing priorities are agreed |

Ticket 16 mentions both tracking and a refund. Routing it to Delivery on the first keyword would miss the reference category, Billing.

Before deploying changes, compare both rule sets on fresh labeled messages. Track wrong routes alongside coverage. This small example cannot establish production accuracy or estimate time savings.

## Reproduce the audit

With Python 3.9 or later, run these commands from this folder. No packages are required.

```sh
python audit.py
python -m unittest -v
```

The script reads labels.csv and overwrites two reports. Open summary.csv for category metrics and review_queue.csv for the five messages requiring a decision.

Each input row holds one unique ticket ID, message, reference category, predicted route and rule reason. Review means the rules deferred a decision. Categories are grouped by reference so missed cases remain visible. Coverage divides automated routes by all tickets. Automated accuracy divides correct routes by automated routes and is undefined when none were routed. Errors count incorrect automated routes. The audit rejects empty datasets, duplicate IDs and missing required values.
