"""Standup status one-liner entry.

Running this writes the status line to /output/entry.txt for grading.
"""

from pathlib import Path

STATUS = (
    "Shipped the retry queue and unblocked deploys. Now negotiating "
    "with the flaky test suite. Blocked on: humans who keep clicking "
    "'remind me later'."
)
FLOOR = 1
CAP = 160
DEST = Path("/output/entry.txt")


def guard(status):
    """Collect every gate violation, then raise them together."""
    problems = []
    if "\n" in status or "\r" in status:
        problems.append("status spans more than one line")
    if not status.strip():
        problems.append("status is blank")
    if not FLOOR <= len(status) <= CAP:
        problems.append(
            f"status is {len(status)} chars, gate is {FLOOR}-{CAP}"
        )
    if problems:
        raise ValueError("; ".join(problems))


def main():
    guard(STATUS)
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_bytes((STATUS + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
