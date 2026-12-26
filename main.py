from pathlib import Path

ENTRY = (
    "I wasn't asleep—I was just turning my camera off in real life, "
    "and apparently I forgot to mute my snoring."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(f"{ENTRY}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
