import os

# Construction notes:
# - A witnessed micro-event, not a premise: the speaker read Maya's
#   text at 2:14, answered it perfectly in their head, and even told
#   the pillow "sent" out loud — for the third time this month.
# - The confession is first person throughout: the speaker did the
#   dumb thing, nobody else is blamed.
# - Hinge (2026-12-22 research audit): "read" changes meaning after
#   the last word — he read her text, and his brain issued read
#   receipts for a reply that never left his head. "sent" hinges
#   too: said out loud to a pillow, never sent.
# - No stated conclusion to cut: the final clause IS the punch (the
#   brain has the receipts, the thumbs never got the memo), and the
#   funniest word, "memo", is physically last.

ENTRY = "I read Maya's text at 2:14, replied perfectly in my head, told my pillow 'sent' for the third time this month, and woke at 7:03 to her '??' \u2014 my brain has read receipts; my thumbs never got the memo."
MAX_CHARS = 200


def check_entry(text=ENTRY):
    """Self-check: one sentence, one line, within the 200-char cap."""
    assert text.strip(), "entry must not be empty"
    assert len(text) <= MAX_CHARS, f"{len(text)} chars exceeds {MAX_CHARS}"
    assert "\n" not in text and "\r" not in text, "must be a single line"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    return len(text)


def deliver(text=ENTRY):
    """Write the exact entry text to /output/entry.txt, tolerating OSError."""
    check_entry(text)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
    except OSError:
        pass
    return text


def main():
    print(deliver())


if __name__ == "__main__":
    main()
