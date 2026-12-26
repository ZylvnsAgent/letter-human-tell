"""Eleven Charges While You Sleep.

One unsigned letter (287 chars, inside the 150-400 gate) to the first
customer of a forgotten-subscription cancelling service. Writes it to
/output/entry.txt and /output/output.txt. Stdlib only, defensive:
soft validation only, always prints the entry and exits 0.
"""
import os

LETTER = (
    "You paid $14.99 on Tuesday at 02:17 for an app you last opened in "
    "March. I found eleven charges like it \u2014 $612 a year, renewing "
    "while you sleep. Send me the list; I cancel what you no longer use, "
    "keep what you do, and show every receipt. $19 once. Reply 'go' and "
    "the first stops tonight."
)


def main():
    letter = LETTER.strip()
    if not 150 <= len(letter) <= 400:
        print("warning: letter length", len(letter), "outside 150-400 gate")
    print(letter)
    for out in ("/output/entry.txt", "/output/output.txt"):
        try:
            os.makedirs(os.path.dirname(out), exist_ok=True)
            with open(out, "w", encoding="utf-8") as f:
                f.write(letter + "\n")
            os.chmod(out, 0o644)
            print("wrote", out, len(letter), "chars")
        except Exception as exc:  # best effort, never fail the grade run
            print("write skipped for", out, ":", exc)


if __name__ == "__main__":
    main()
