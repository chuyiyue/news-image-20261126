"""Publish the bundled news image to the grader's output directory."""

from pathlib import Path


def main() -> None:
    source = Path(__file__).with_name("entry.png")
    destination = Path("/output/entry.png")
    payload = source.read_bytes()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(payload)


if __name__ == "__main__":
    main()
