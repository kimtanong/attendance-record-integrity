# Attendance Record Integrity

[![PyPI version](https://img.shields.io/pypi/v/attendance-record-integrity)](https://pypi.org/project/attendance-record-integrity/) [![Package checks](https://github.com/kimtanong/attendance-record-integrity/actions/workflows/package.yml/badge.svg?branch=main)](https://github.com/kimtanong/attendance-record-integrity/actions/workflows/package.yml)

[![Tests](https://github.com/kimtanong/attendance-record-integrity/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/kimtanong/attendance-record-integrity/actions/workflows/tests.yml)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE) [![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/)

A standalone utility for validating a student roster against a **one-row-per-student roster-style export**, not a raw event log. All data is fictional. It is not the source code of any client or TetraBit production system.

## Install from PyPI

```sh
python -m pip install attendance-record-integrity
```

[Public PyPI package](https://pypi.org/project/attendance-record-integrity/) · Published version: 0.2.0.

## Try it in a minute

Create two small fictional CSV files in an empty working directory:

```sh
printf 'student_id,section\nS001,Alpha\nS002,Beta\n' > roster.csv
printf 'student_id,section\nS001,Beta\nS002,Beta\n' > records.csv
attendance-audit roster.csv records.csv
```

The counts match, but S001 has the wrong section. The expected audit exit code is 1 (discrepancies found). No real student data is needed.

To see a clean result, put S001 back in Alpha in a separate file. This keeps the original mismatch available for comparison.

```sh
printf 'student_id,section\nS001,Alpha\nS002,Beta\n' > corrected.csv
attendance-audit roster.csv corrected.csv && echo "Roster check passed"
```

Both exports contain two rows. Only the corrected export should print `Roster check passed` (exit code 0). An exit code of 2 means the input is invalid. Check the CSV headers before interpreting the result.

## Download and install

See [GitHub Releases](https://github.com/kimtanong/attendance-record-integrity/releases) for versioned distributions. Starting with v0.2.0, releases are configured to include a Python wheel and source distribution. Download the wheel and its checksum file, verify the checksum, and install it with `python -m pip install /path/to/downloaded.whl` (replace the path with the actual filename).

## Install from source

From a cloned repository, preferably in a virtual environment:

```sh
python -m pip install .
attendance-audit roster.csv records.csv
attendance-summary roster.csv records.csv
```

The package exposes `attendance_record_integrity.audit`, `load` and `summarize` for integration into Python programs. The commands above install the local source rather than the published PyPI distribution.

## Run

Python 3.9+; no third-party packages.

```sh
python -m unittest -v
python validate.py roster.csv records.csv
python summary.py roster.csv records.csv
```

Exit status: 0 = no flagged discrepancies, 1 = discrepancies found, 2 = invalid input. The supplied synthetic example intentionally returns 1. See [example-report.json](example-report.json).

## What the example demonstrates

Identical counts can hide missing and unexpected students, duplicated IDs and incorrect section assignments. Compare stable IDs and authoritative section membership, not totals alone. `observed_unique_by_section` counts distinct ID–section pairs, so an ID assigned to two sections can appear in both totals. Real deployments should reconcile the authoritative roster, enforce access controls, and keep audit exports private.

## Documentation

- [Why accurate student attendance records require more than matching headcounts](article.md)
- [Designing reduced-detail attendance integrity reports](docs/reduced-detail-audit-reporting.md)

The reduced-detail command outputs aggregate counts without direct student identifiers. Aggregate data can still be sensitive; use proper authorization and disclosure controls for real student records.

## Contributing

Bug reports, feature requests, documentation improvements and pull requests are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) to get started. Please use synthetic examples only and never share real student data in issues or pull requests.

## License

Released under the [MIT License](LICENSE). You may use, modify and redistribute the project subject to its license terms.

## Maintainer

Published on the professional GitHub account of **Kim Angelo Tanong (Kim Tanong)**, Software Developer and Founder of TetraBit IT Solutions.

- Personal portfolio: https://kimangelotanong.pages.dev/
- Company: https://tetrabit.pages.dev/

