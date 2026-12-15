import unittest
from validate import audit

class AuditTests(unittest.TestCase):
    def test_clean(self):
        r = audit([('A','X')], [('A','X')])
        for k in ('missing_ids','unexpected_ids','duplicate_ids','section_mismatches'):
            self.assertEqual(r[k], [])
    def test_same_total_wrong_records(self):
        r = audit([('A','X'),('B','Y')], [('A','Y'),('C','X')])
        self.assertEqual(r['expected_students'], r['unique_recorded_students'])
        self.assertEqual(r['missing_ids'], ['B']); self.assertEqual(r['unexpected_ids'], ['C'])
        self.assertEqual(r['section_mismatches'], [{'student_id':'A','expected':'X','observed':'Y'}])
    def test_duplicate_export(self):
        self.assertEqual(audit([('A','X')],[('A','X'),('A','X')])['duplicate_ids'], ['A'])
    def test_ambiguous_roster(self):
        with self.assertRaises(ValueError):
            audit([('A','X'),('A','Y')], [])
    def test_conflicting_section(self):
        r = audit([('A','X')],[('A','X'),('A','Y')])
        self.assertEqual(r['duplicate_ids'], ['A']); self.assertEqual(len(r['section_mismatches']), 1)

if __name__ == '__main__': unittest.main()
