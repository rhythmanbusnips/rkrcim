#!/usr/bin/env python3
# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
"""Reset demo data to a clean state (empty transactions)."""

from pathlib import Path


def main() -> int:
    Path("data/transactions.json").write_text("[]", encoding="utf-8")
    print("Reset transactions.json to empty demo state.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
