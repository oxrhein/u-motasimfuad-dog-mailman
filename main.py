"""The Dog Reviews the Mailman - make.fun entry.

Writes a single funny one-line review a dog gives the mailman to entry.txt.
Stdlib only, no network, deterministic. The gate (RULES.txt) allows 1-200
characters, so the line is guarded to that range before it is written.
"""

import os

# One line, 167 characters. The gate (RULES.txt) allows 1-200.
LINE = "Five stars for the mailman: he arrives on time every day, always escapes before I can bite him, and the envelopes taste better than the bills inside. Would bark again."

def main():
    assert 1 <= len(LINE) <= 200, "one-liner must be 1-200 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
