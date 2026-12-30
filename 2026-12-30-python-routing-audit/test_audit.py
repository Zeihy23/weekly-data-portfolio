import unittest
from audit import audit, metrics

ticket = dict(id='1', message='Late parcel', reference='Delivery',
              prediction='Billing', reason='single match')


class AuditTests(unittest.TestCase):
    def test_wrong_route(self):
        self.assertEqual(audit([ticket]), ({'Delivery': [1, 0, 1]}, []))

    def test_review_only(self):
        row = dict(ticket, prediction='Review')
        groups, queue = audit([row])
        self.assertEqual(queue, [row])
        self.assertEqual(metrics(*groups['Delivery'])[-2:], ['0.0%', 'N/A'])

    def test_invalid_input(self):
        for rows in ([], [ticket, ticket], [dict(ticket, reference='')]):
            with self.assertRaises(ValueError):
                audit(rows)

    def test_accuracy_denominator(self):
        self.assertEqual(metrics(4, 2, 1)[-2:], ['50.0%', '50.0%'])
