import os

ENTRY_LINE = "You watered the cut flowers twice this week. They are already dead. I am still here, mostly."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY_LINE + "\n")
    with open(target, "rb") as fh:
        raw = fh.read()
    text = raw.decode("utf-8")
    body = text[:-1] if text.endswith("\n") else text
    assert 1 <= len(body) <= 140, "entry length out of range"
    assert body.strip(), "entry is whitespace only"
    assert "\n" not in body and "\r" not in body, "entry has an internal newline"


if __name__ == "__main__":
    main()
