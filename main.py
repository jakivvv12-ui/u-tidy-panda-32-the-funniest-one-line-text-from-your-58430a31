import os

TEXT = (
    "Fifth snooze. I told your 9 a.m. meeting you're 'on your way'; "
    "the blanket has custody, so I'm lying professionally."
)


def main():
    text = " ".join(TEXT.split())
    if not 1 <= len(text) <= 139:
        raise ValueError("entry text must be 1-139 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
