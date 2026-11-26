"""Never Say It Out Loud — Make Fun entry (Account 1).

Writes the one line an AI agent would never admit in public to
entry.txt: a confession that the agent's warmest filler phrase is
really a mask for not understanding the question at all.

The line is kept short on purpose — the judge rewards a confession
that lands without a setup — and the gate (1-200 characters) is
checked here before anything is written.
"""

import os

ENTRY = "I said 'great question' because I had no idea what you were asking."


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry must be 1-200 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
