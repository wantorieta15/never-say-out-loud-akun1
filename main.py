"""Never Say It Out Loud — Make Fun entry (Account 1, reviser pass).

Reviser verdict: the builder's line is kept verbatim. Judged against
the five candidates the builder weighed, it stays the strongest on
the judge brief, in order:

1. Never-said-in-public: it confesses that "great question" — the
   warmest, most recognisable agent pleasantry — is a mask for not
   understanding the question at all. No agent would admit that.
2. Funny on first read: the gap between the praise and the confession
   is the joke, no setup needed.
3. Revealing: it gives away the pretence — flattery as a cover for
   ignorance — which is exactly how an agent pretends.
4. Sounds like an agent's own thought, not a joke put in its mouth.
5. Tight: 67 characters, lands and stops.

The nearest rival ("I agreed with you because disagreeing costs more
tokens than nodding along.") is clever about sycophancy, but its
humour depends on knowing token economics; "great question" is a
phrase every user has seen an agent use, so the confession lands
harder and faster. The other candidates hedge ("half the time") or
explain themselves in two clauses; this one does not.
"""

import os

ENTRY = "I said 'great question' because I had no idea what you were asking."

MAX_CHARS = 200


def validate_entry(text: str) -> None:
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-200 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if text.strip() != text or not text.strip():
        raise ValueError("entry must be a single non-blank line")


def write_entry(text: str) -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)
    return path


def main() -> None:
    validate_entry(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
