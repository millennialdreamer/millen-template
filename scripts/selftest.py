"""Offline self-test: replace with real checks. Must need no network and no model."""
import sys


def main() -> int:
    checks = []  # (name, passed)
    failed = [name for name, ok in checks if not ok]
    for name in failed:
        print(f"FAIL  {name}")
    print("All passed" if not failed else f"{len(failed)} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
