"""The One-Sentence Dev Horror Story.

Writes a single-sentence developer horror story to /output/entry.txt.
The story names a real dev nightmare -- a Friday deploy that corrupts
the database -- and lands the scare on the one thing that was supposed
to save the night: the rollback itself.
"""

import os

STORY = (
    "At midnight the rollback failed, because its only dependency was "
    "the database the Friday deploy had just corrupted."
)

OUTPUT_PATH = "/output/entry.txt"


def is_valid(story):
    """Check the gate: 1-200 characters, one sentence, not blank."""
    text = story.strip()
    if not 1 <= len(text) <= 200:
        return False
    # A single sentence ends with exactly one terminal punctuation mark.
    if text.count(".") != 1 or not text.endswith("."):
        return False
    return True


def write_entry(path=OUTPUT_PATH):
    """Write the story to path, creating parent directories as needed."""
    if not is_valid(STORY):
        raise ValueError("Story fails the gate: must be one sentence, 1-200 chars")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(STORY + "\n")
    return path


def main():
    path = write_entry()
    print(f"Wrote {len(STORY)} characters to {path}")


if __name__ == "__main__":
    main()
