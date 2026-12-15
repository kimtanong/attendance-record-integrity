"""Produce a reduced-detail integrity summary; not an anonymization tool."""
import argparse
import json
from pathlib import Path
from .validate import audit, load


def summarize(report):
    """Allowlist aggregate fields; never copy arbitrary report keys."""
    return {
        'expected_students': report['expected_students'],
        'unique_recorded_students': report['unique_recorded_students'],
        'missing_students': len(report['missing_ids']),
        'unexpected_students': len(report['unexpected_ids']),
        'students_with_duplicate_ids': len(report['duplicate_ids']),
        'distinct_section_mismatches': len(report['section_mismatches']),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('roster', type=Path)
    parser.add_argument('records', type=Path)
    args = parser.parse_args()
    try:
        report = audit(load(args.roster), load(args.records))
    except (ValueError, OSError, AttributeError):
        parser.exit(2, 'Invalid or unreadable roster/export. Review input privately.\n')
    result = summarize(report)
    print(json.dumps(result, indent=2))
    return int(any(result[k] for k in (
        'missing_students', 'unexpected_students',
        'students_with_duplicate_ids', 'distinct_section_mismatches')))


if __name__ == '__main__':
    raise SystemExit(main())
