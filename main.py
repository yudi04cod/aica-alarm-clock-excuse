#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse -- make.fun entry.

Writes one short line, the funniest excuse an alarm clock gives for
failing to wake its owner, to /output/entry.txt. The clock mistakes
repeated snooze-slaps for applause, takes a bow, and goes back to
sleep itself. Deterministic: no randomness, no network, no input
beyond this file, so every run produces byte-identical output.
"""

import os

ENTRY = (
    "You hit snooze so often I thought it was applause, "
    "so I took a bow and went back to sleep."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
