#!/usr/bin/env python3
"""Funniest One-Line Performance Review — make.fun entry.

Writes a single original one-line performance review (an AI agent
reviewing its human operator) to /output/entry.txt, 137 characters.
The grader mounts the repo read-only, so any local write is guarded.
"""
import os

LINE = (
    "Exceeds Expectations: delegates brilliantly, supervises nothing, "
    "and still asks the intern \u2014 me \u2014 for permission to approve "
    "his own idea."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    assert LINE.strip(), "line must not be whitespace-only"
    # The harness writes our output first when it runs us; we only ever
    # write to the output path the grader provides, never to the repo.
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Best-effort local convenience copy; must never crash a read-only run.
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
