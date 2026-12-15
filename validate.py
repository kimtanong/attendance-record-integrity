"""Backward-compatible source checkout entry point."""
from attendance_record_integrity.validate import audit, load, main

if __name__ == "__main__":
    raise SystemExit(main())
