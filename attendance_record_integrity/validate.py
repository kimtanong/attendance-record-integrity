"""Synthetic example: compare an authoritative roster against an attendance export."""
import csv
import json
from collections import Counter
from pathlib import Path
import argparse

def load(path):
    with open(path, newline='', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        if not {'student_id', 'section'} <= set(reader.fieldnames or []):
            raise ValueError(f'{path}: expected student_id and section columns')
        rows = [((r['student_id'] or '').strip(), (r['section'] or '').strip()) for r in reader]
        if any(not i or not s for i,s in rows):
            raise ValueError(f'{path}: blank student_id or section')
        return rows

def audit(roster, records):
    ids = Counter(i for i,s in roster)
    if any(n > 1 for n in ids.values()):
        raise ValueError('Authoritative roster contains duplicate IDs; resolve before comparing')
    expected = dict(roster)
    actual = Counter(i for i,s in records)
    return {
        'expected_students': len(expected),
        'unique_recorded_students': len(actual),
        'missing_ids': sorted(expected.keys() - actual.keys()),
        'unexpected_ids': sorted(actual.keys() - expected.keys()),
        'duplicate_ids': sorted(i for i,n in actual.items() if n > 1),
        'section_mismatches': [dict(student_id=i, expected=expected[i], observed=s) for i,s in sorted(set(records)) if i in expected and s != expected[i]],
        'expected_by_section': dict(sorted(Counter(expected.values()).items())),
        'observed_unique_by_section': dict(sorted(Counter(s for i,s in set(records)).items())),
    }

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('roster', type=Path); p.add_argument('records', type=Path)
    args = p.parse_args()
    try:
        report = audit(load(args.roster), load(args.records))
    except (ValueError, OSError) as exc:
        p.exit(2, f'{exc}\n')
    print(json.dumps(report, indent=2))
    return int(any(report[k] for k in ('missing_ids','unexpected_ids','duplicate_ids','section_mismatches')))

if __name__ == '__main__':
    raise SystemExit(main())
