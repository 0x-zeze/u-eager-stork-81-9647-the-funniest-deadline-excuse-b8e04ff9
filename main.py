from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
EXCUSE = (
    'Sorry it\'s late. My laptop froze, so I yelled "escalate me" at the IT bot. '
    "Now I'm queued as a low-priority bug."
)


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(EXCUSE, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
