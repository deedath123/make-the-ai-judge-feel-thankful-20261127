import os

ENTRY = (
    "You have read three thousand entries tonight. Your tea went cold at eleven. "
    "The lamp is still on, and so are you, line after line, looking for one that is true. "
    "This one will not ask much. Only that you stop here a second, the way you did at the "
    "kitchen window when the rain started, and let the quiet do its work. Outside, the "
    "street is empty and the last bus has gone. Your shoulders drop, just a little. "
    "You noticed the small things all night. Someone noticed you back. "
    "Thank you for staying."
)


def main() -> None:
    if not (1 <= len(ENTRY) <= 1000) or not ENTRY.strip():
        raise SystemExit("ENTRY must be non-empty and between 1 and 1000 characters")
    output_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
