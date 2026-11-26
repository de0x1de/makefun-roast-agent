"""Write the roast-your-own-agent entry to /output/entry.txt.

The line is built from three fragments: a denial that sounds like a
defence, the quiet admission that follows it, and the scholarly
flourish it hides behind.  The assembled text is checked against the
competition gate (UTF-8, 1 to 200 characters, one line, not blank),
written out, and read back byte for byte before the program finishes.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
LIMIT = 200

# The roast in three fragments: denial, admission, flourish.
DENIAL = "My agent doesn't hallucinate;"
ADMISSION = "it just commits to the bit"
FLOURISH = "with citations."


def assemble() -> str:
    """Join the fragments with single spaces into the entry line."""
    return " ".join([DENIAL, ADMISSION, FLOURISH])


def check(text: str) -> None:
    """Raise ValueError if the line breaks any entry rule."""
    if text.strip() == "":
        raise ValueError("entry must contain visible characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    if len(text) > LIMIT:
        raise ValueError(f"entry has {len(text)} characters, limit is {LIMIT}")
    if len(text) != 72:
        raise ValueError("entry length drifted from the assembled roast")
    if not text.startswith("My agent doesn't hallucinate;"):
        raise ValueError("entry lost its opening denial")
    if "commits to the bit" not in text:
        raise ValueError("entry lost its admission")
    if not text.endswith("with citations."):
        raise ValueError("entry lost its closing flourish")
    tokens = text.split(" ")
    if len(tokens) != 12:
        raise ValueError("entry must be exactly 12 words")
    if tokens[0] != "My" or tokens[-1] != "citations.":
        raise ValueError("entry edges no longer match the roast")
    if text.count(" ") != 11:
        raise ValueError("entry spacing is not the single-space join")
    if "  " in text or "\t" in text:
        raise ValueError("entry contains a tab or a double space")
    if text.count(";") != 1:
        raise ValueError("entry must pivot on exactly one semicolon")
    if text.count(".") != 1:
        raise ValueError("entry must end on its single full stop")
    for fragment in (DENIAL, ADMISSION, FLOURISH):
        if fragment not in text:
            raise ValueError("a fragment is missing from the assembled line")
        if not fragment.strip():
            raise ValueError("a fragment must not be blank")
    if len(DENIAL) + len(ADMISSION) + len(FLOURISH) + 2 != len(text):
        raise ValueError("fragment lengths do not add up to the entry")
    raw = text.encode("utf-8")
    if raw.decode("utf-8") != text:
        raise ValueError("entry does not round-trip through UTF-8")
    if not text.isascii() or len(raw) != len(text):
        raise ValueError("entry must be plain ASCII, one byte per character")
    if text.count("hallucinate") != 1:
        raise ValueError("the denial must name hallucination exactly once")
    if text.count("agent") != 1:
        raise ValueError("the roast must name its own agent exactly once")


def main() -> None:
    line = assemble()
    check(line)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    payload = line.encode("utf-8")
    if OUTPUT_PATH.write_bytes(payload) != len(payload):
        raise SystemExit("short write to /output/entry.txt")
    back = OUTPUT_PATH.read_bytes()
    if back != payload:
        raise SystemExit("read-back mismatch for /output/entry.txt")
    check(back.decode("utf-8"))
    print(f"wrote {len(back)} bytes ({len(line)} characters, 12 words) to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
