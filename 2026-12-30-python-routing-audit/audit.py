"""Audit automated support routing against reference labels."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def audit(rows):
    seen, groups, queue = set(), {}, []
    for row in rows:
        if any(not row.get(k, '').strip() for k in ('id','message','reference','prediction','reason')):
            raise ValueError('Missing ticket data')
        if row['id'] in seen:
            raise ValueError('Duplicate ticket ID')
        seen.add(row['id'])
        ref, pred = row['reference'], row['prediction']
        counts = groups.setdefault(ref, [0, 0, 0])
        counts[0] += 1
        if pred == 'Review':
            counts[1] += 1
            queue.append(row)
        elif pred != ref:
            counts[2] += 1
    if not seen:
        raise ValueError('Empty input')
    return groups, queue


def metrics(total, review, errors):
    auto = total - review
    accuracy = f'{1-errors/auto:.1%}' if auto else 'N/A'
    return [total, auto, review, errors, f'{auto/total:.1%}', accuracy]


def main():
    with (ROOT/'labels.csv').open(newline='', encoding='utf-8-sig') as source:
        reader = csv.DictReader(source)
        groups, queue = audit(reader)
        fields = reader.fieldnames
    with (ROOT/'review_queue.csv').open('w', newline='', encoding='utf-8') as out:
        writer = csv.DictWriter(out, fieldnames=fields)
        writer.writeheader()
        writer.writerows(queue)
    with (ROOT/'summary.csv').open('w', newline='', encoding='utf-8') as out:
        writer = csv.writer(out)
        writer.writerow(['category','tickets','automated','review','errors','coverage','auto_accuracy'])
        for name, counts in sorted(groups.items()):
            writer.writerow([name, *metrics(*counts)])
        writer.writerow(['Overall', *metrics(*map(sum, zip(*groups.values())))])


if __name__ == '__main__':
    main()
