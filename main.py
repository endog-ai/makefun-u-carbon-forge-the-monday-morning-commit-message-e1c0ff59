"""The Monday Morning Commit Message -- entry writer.

The contest wants a single commit-message sentence that tells the
story of a Monday-morning outage. This script drops exactly that
sentence into entry.txt, inside the folder the grader points at
(MAKEFUN_OUTPUT_DIR, or /output when that is unset). It only uses
the standard library, never touches the network, and always writes
the same bytes, so every run produces the identical file.
"""

from pathlib import Path
import os

# The one sentence the contest asks for: a Monday-morning commit
# message that owns up to the outage in a single line.
COMMIT_MESSAGE = "fix: the Monday outage was a cron job that only fires on Mondays, so until today it had never once run"


def resolve_output_dir():
    """Work out where the grader wants the entry file.

    The harness tells us through MAKEFUN_OUTPUT_DIR; when it says
    nothing we fall back to the plain /output folder it always
    provides. Either way we create it first so the write below
    never fails on a missing directory.
    """
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def main():
    destination = resolve_output_dir() / "entry.txt"
    destination.write_text(COMMIT_MESSAGE, encoding="utf-8")


if __name__ == "__main__":
    main()
