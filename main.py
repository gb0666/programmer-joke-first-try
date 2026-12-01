import os

LINE = "My code worked on the first try. I spent the rest of the day figuring out what I broke."

def main():
    text = LINE
    if not 1 <= len(text) <= 140:
        raise SystemExit(f"entry length {len(text)} outside 1-140")
    if not text.strip():
        raise SystemExit("entry is whitespace-only")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)

if __name__ == "__main__":
    main()
