"""Backward-compatible source checkout entry point."""
from attendance_record_integrity.summary import summarize, main

if __name__ == "__main__":
    raise SystemExit(main())
