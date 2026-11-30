"""Install the rendered news digest in the grader's output directory."""

import argparse
from pathlib import Path
from shutil import copyfile


def publish() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("/output"))
    output_dir = parser.parse_args().output_dir
    output_dir.mkdir(parents=True, exist_ok=True)
    copyfile(Path(__file__).resolve().parent / "entry.png", output_dir / "entry.png")


if __name__ == "__main__":
    publish()
