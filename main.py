from pathlib import Path

COPY = "My smartwatch asked if I'm doing cardio—no, I just opened my banking app."


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(f"{COPY}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
