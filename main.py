"""The Houseplant's Complaint, One Line.

Writes one fixed text message to /output/entry.txt: the line a
houseplant sends its owner after a week without water. The line was
chosen in-session (Best-of-18 + pairwise, strict-judge rubric) and is
shipped here as a literal. No network, no files read, no randomness:
the same bytes come out on every run, so the grader sees exactly the
text that was judged in the local check.
"""

import os

ENTRY = (
    "I survived seven days on the moisture of your sighs. "
    "Your sighs, it turns out, are also dry."
)


def _validate(text):
    """Mirror the bounty gate: 1-140 chars, one line, at most 20 words."""
    if not 1 <= len(text) <= 140:
        raise SystemExit("entry out of gate: %d chars" % len(text))
    if "\n" in text or "\r" in text:
        raise SystemExit("entry out of gate: not a single line")
    if len(text.split()) > 20:
        raise SystemExit("entry out of gate: over 20 words")
    if not text.strip():
        raise SystemExit("entry out of gate: whitespace only")


def _output_path():
    """Resolve the entry file, honouring the grader's output dir."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    _validate(ENTRY)
    path = _output_path()
    with open(path, "wb") as handle:
        handle.write(ENTRY.encode("utf-8"))
    os.chmod(path, 0o644)
    print("wrote %d bytes to %s" % (len(ENTRY.encode("utf-8")), path))


if __name__ == "__main__":
    main()
