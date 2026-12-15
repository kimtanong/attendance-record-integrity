# Attendance Record Integrity — Python reference example

A standalone example of validating a student roster against a **one-row-per-student roster-style export**, not a raw event log. All data is fictional. It is not the source code of any client or TetraBit production system.

## Run

Python 3.9+; no third-party packages.

```sh
python -m unittest -v
python validate.py roster.csv records.csv
```

Exit status: 0 = no flagged discrepancies, 1 = discrepancies found, 2 = invalid input. The supplied synthetic example intentionally returns 1. See [example-report.json](example-report.json).

## What the example demonstrates

Identical counts can hide missing and unexpected students, duplicated IDs and incorrect section assignments. Compare stable IDs and authoritative section membership, not totals alone. `observed_unique_by_section` counts distinct ID–section pairs, so an ID assigned to two sections can appear in both totals. Real deployments should reconcile the authoritative roster, enforce access controls, and keep audit exports private.

Read the accompanying technical article: [Why accurate student attendance records require more than matching headcounts](article.md).

## Publication

Published on the professional GitHub account of **Kim Angelo Tanong (Kim Tanong)**, Software Developer and Founder of TetraBit IT Solutions.

- Personal portfolio: https://kimangelotanong.pages.dev/
- Company: https://tetrabit.pages.dev/

This AI-assisted reference example is illustrative, not a claim that any client used this implementation. No production code, credentials or student records are included. No open-source license has been selected; public visibility does not grant a general reuse license.
