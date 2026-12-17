import os

LINE = "I was taste-testing for poison, as I had for all 23 cookies; this one simply passed last."


def main():
    if not 1 <= len(LINE) <= 120 or not LINE.strip():
        raise ValueError("line must be 1-120 non-blank characters")
    out = os.environ.get("ENTRY_OUT") or "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
