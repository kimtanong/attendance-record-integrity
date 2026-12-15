import json
import unittest
from summary import summarize
from validate import audit


class SummaryTests(unittest.TestCase):
    def test_equal_totals_still_flag_errors(self):
        result = summarize(audit([('A','X'),('B','Y')], [('A','Y'),('C','X'),('A','Y')]))
        self.assertEqual(result, {
            'expected_students': 2, 'unique_recorded_students': 2,
            'missing_students': 1, 'unexpected_students': 1,
            'students_with_duplicate_ids': 1, 'distinct_section_mismatches': 1,
        })

    def test_no_ids_sections_or_arbitrary_fields(self):
        report = audit([('STUDENT_SECRET','SECTION_SECRET')], [])
        report['arbitrary'] = 'DO_NOT_COPY'
        output = json.dumps(summarize(report))
        for secret in ('STUDENT_SECRET', 'SECTION_SECRET', 'DO_NOT_COPY'):
            self.assertNotIn(secret, output)

    def test_clean_report(self):
        result = summarize(audit([('A','X')], [('A','X')]))
        self.assertEqual(list(result.values()), [1, 1, 0, 0, 0, 0])

    def test_mismatch_count_is_distinct_pairs_not_students(self):
        result = summarize(audit([('A','X')], [('A','Y'),('A','Z'),('A','Y')]))
        self.assertEqual(result['students_with_duplicate_ids'], 1)
        self.assertEqual(result['distinct_section_mismatches'], 2)


if __name__ == '__main__':
    unittest.main()
