"""Reconcile a synthetic clinic appointment export using Python 3."""
import csv
from collections import defaultdict, Counter
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LABELS = {'seen':'completed', 'completed':'completed', 'no show':'no-show',
          'missed':'no-show', 'cancelled':'canceled', 'canceled':'canceled'}


def parse_date(value):
    for fmt in ('%Y-%m-%d', '%m/%d/%Y'):
        try:
            return datetime.strptime(value.strip(), fmt).date().isoformat()
        except ValueError:
            pass
    return ''


def reconcile(rows):
    groups = defaultdict(list)
    clean, review = [], []
    for line, raw in enumerate(rows, 2):
        key, date, status = raw
        key = key.strip().upper()
        date = parse_date(date)
        status = LABELS.get(' '.join(status.lower().replace('-', ' ').split()))
        errors = [msg for value, msg in [(key,'missing ID'), (date,'invalid date'),
                                         (status,'unknown status')] if not value]
        if errors:
            review.append([line, *raw, ', '.join(errors)])
        else:
            groups[key].append((line, raw, (key, date, status)))
    for group in groups.values():
        conflict = len({entry[2] for entry in group}) > 1
        for i, (line, raw, normalized) in enumerate(group):
            if conflict or i:
                review.append([line, *raw, 'conflict' if conflict else 'duplicate'])
            else:
                clean.append(normalized)
    return clean, sorted(review)


def main():
    with (ROOT / 'raw.csv').open(newline='') as f:
        header, *rows = csv.reader(f)
    clean, review = reconcile(rows)
    assert len(rows) == len(clean) + len(review)
    assert len(set(row[0] for row in clean)) == len(clean)
    assert reconcile(clean) == (clean, [])
    for name, columns, data in [('clean.csv', header, clean),
                                 ('review.csv', ['line', *header, 'reason'], review)]:
        with (ROOT / name).open('w', newline='') as f:
            csv.writer(f).writerows([columns, *data])
    counts = Counter(row[2] for row in clean)
    print(counts, Counter(row[-1] for row in review))
    total = counts['completed'] + counts['no-show']
    print('No-show rate', format(counts['no-show']/total, '.1%') if total else 'N/A')


if __name__ == '__main__':
    main()
