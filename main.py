# One honest excuse for leaving someone on read.
import os

LINE = "I saw it, typed 'haha' in my head, felt the conversation was complete, and only realized today you were not telepathic."
LIMIT = 160

def main() -> None:
    # Guard the one-line format before writing the entry file.
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must stay on a single line")
    if not 1 <= len(LINE) <= LIMIT:
        raise ValueError(f"entry length {len(LINE)} outside 1..{LIMIT}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
