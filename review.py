"""Replay a fixed review contract without needing a live coding agent."""
import argparse
import json
from pathlib import Path

import workers


SUBMISSIONS = {"first": workers.first, "revised": workers.revised}


def check(import_ids, cases):
    if not cases:
        raise ValueError("An empty contract cannot pass")
    failures = []
    for case in cases:
        expected = case["expected_ids"]
        actual = import_ids(case["csv"])
        if actual != expected:
            failures.append(f"{case['name']}: expected {expected}, got {actual}")
    return failures


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("attempt", nargs="?", choices=SUBMISSIONS)
    choice = parser.parse_args().attempt
    cases = json.loads(Path(__file__).with_name("contract.json").read_text())
    outcomes = {}
    for name in ([choice] if choice else SUBMISSIONS):
        print(f"{name} | worker report (simulated): complete")
        failures = check(SUBMISSIONS[name], cases)
        for failure in failures:
            print("  FAIL", failure)
        print(f"  {len(cases) - len(failures)}/{len(cases)} passed")
        print("  Return to worker" if failures else "  Await human review")
        outcomes[name] = not failures
    if choice:
        return int(not outcomes[choice])
    return int(outcomes != {"first": False, "revised": True})


if __name__ == "__main__":
    raise SystemExit(main())
