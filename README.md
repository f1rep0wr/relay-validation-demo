# Relay | Checking an agent's work

A coding agent says a CSV importer preserves every row. The tests pass on a file
with a final newline. What happens if the file ends immediately after its last value?

This is a small, standalone demonstration of a design decision from Relay,
a local workflow for coordinating Claude Code and Codex CLI. A reviewer specifies
the acceptance checks before the worker starts. The worker's report and the
evidence that determines whether the change can advance stay separate.

## Run the review

With Python 3.10 or newer, run these commands from the repository root.
No dependencies, credentials or agent installations are required.

```sh
python review.py
python -m unittest -v
```

The first command replays two **simulated** submissions against the same
[acceptance cases](contract.json). Both workers claim success.

| Case | Expected IDs | First attempt | Revision |
| --- | --- | --- | --- |
| Final newline | 01, 02 | 01, 02 | 01, 02 |
| No final newline | 01, 02 | 01 | 01, 02 |
| Header alone | none | none | none |
| Quoted field spanning two lines | 03 | 03 | 03 |

The first implementation discards the last element of a newline split.
That element is empty only when a newline terminates the file. The revision
hands the entire stream to the CSV parser. Comparing the IDs in order also
catches a duplicate that would pass a row-count check.

## Inspect a decision

```sh
python review.py first
python review.py revised
```

Single-submission mode exits with code 1 for a failed check and 0 when all
checks pass. The two-submission replay exits successfully when the expected
failure and recovery both occur. To extend the review, add a case to
`contract.json` and rerun the checks.

[Worker examples](workers.py) only parse text. The [reviewer](review.py)
owns the expectations and decides whether to return the change or request
human review. Passing leaves approval to a person. This example runs two
trusted local functions, without running agent-generated code, installing
hooks, contacting GitHub or merging anything. It illustrates the review step
of Relay and omits the private orchestration environment.
