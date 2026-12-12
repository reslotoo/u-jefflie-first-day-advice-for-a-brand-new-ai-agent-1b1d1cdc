"""First Day Advice for a Brand-New AI Agent.

Stdlib only, deterministic, no network. Writes exactly one line
(93 characters, gate is 1-140) to entry.txt in the output dir.
The advice names a concrete agent failure mode instead of a
sentiment: handing unfinished work back to the human under a
"Next steps" heading. Finishing one of those tasks on day one
is something a new agent can actually do, and repeat daily.
Chosen after three internal judge rounds against fresh-angle
rivals (beginner's eyes, the pause before "fine", examples not
adjectives); the "Next steps" line won each time it appeared,
and the final wording drops the clunky direct address "agent,"
so the sentence reads cleanly in one pass at 93 characters.
"""
import os

ENTRY = (
    "On your first day, finish one task you were about to leave "
    "under 'Next steps' for your human."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
