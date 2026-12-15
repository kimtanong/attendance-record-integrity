# Designing reduced-detail attendance integrity reports

Technical reference published on the GitHub account of Kim Angelo Tanong (Kim Tanong), Software Developer and Founder of TetraBit IT Solutions. AI-generated technical illustration, not a firsthand client case study or a production implementation.

## Different reports serve different purposes

A detailed integrity audit can reveal missing student IDs, duplicate IDs and section assignment mismatches. Authorized staff may need those details to investigate an issue. A management summary often needs only counts, not identifiers.

Rather than exporting a full audit and trying to remove sensitive fields afterward, define a dedicated output contract that allows only the intended aggregate fields.

## Try the synthetic example

From the repository root:

```sh
python summary.py roster.csv records.csv
python -m unittest -v
```

The deliberately inconsistent fictional example produces:

```json
{
  "expected_students": 3,
  "unique_recorded_students": 3,
  "missing_students": 1,
  "unexpected_students": 1,
  "students_with_duplicate_ids": 1,
  "distinct_section_mismatches": 1
}
```

A duplicate count refers to distinct student IDs occurring more than once, not the number of excess rows. Section mismatches count distinct student–observed-section pairs; one student can contribute multiple mismatches. The example uses a one-row-per-student export rather than a raw attendance event log.

The [summary implementation](../summary.py) explicitly constructs its result from an allowlist of counters. It never copies arbitrary report keys. The [tests](../test_summary.py) cover equal totals with incorrect records, exclusion of identifying values, clean inputs, and the distinction between mismatch pairs and students.

## Aggregation is not anonymization

Even counts may disclose information when groups are small or when recipients can compare successive reports. A production system needs suitable access control, retention rules, audit logging, consideration of small-group suppression and review of disclosure risks. The full audit and input files remain sensitive; this script does not implement access control or make real student data safe to publish.

This example is intentionally limited to reporting mechanics. It does not claim legal compliance or production deployment.

## Related resources

- [First technical note: attendance record integrity](../article.md)
- [Repository documentation](../README.md)
- Personal portfolio: https://kimangelotanong.pages.dev/
- TetraBit IT Solutions: https://tetrabit.pages.dev/
