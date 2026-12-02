import os

ENTRY_LINE = "You watered the cut flowers twice this week. They are already dead. I am still here, mostly."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE + "\n")
    with open(output_path, "rb") as check_handle:
        raw_bytes = check_handle.read()
    decoded = raw_bytes.decode("utf-8")
    body = decoded.rstrip("\n")
    assert 1 <= len(body) <= 140, "entry length outside 1-140"
    assert body.strip(), "entry is whitespace only"
    assert "\n" not in body, "entry has an internal newline"


if __name__ == "__main__":
    main()
