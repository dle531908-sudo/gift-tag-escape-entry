"""Entrypoint for The Strangest Gift Tag Under the Christmas Tree bounty. Writes the chosen line to entry.txt and stdout."""

from pathlib import Path
import os

CHOSEN_LINE = "To Sam: This gift has escaped twice. If it rattles, help it finish the job."


def find_output_folder() -> Path:
    override = os.getenv("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override)
    system_dir = Path("/output")
    if system_dir.is_dir():
        return system_dir
    return Path(__file__).resolve().parent / "output"


def write_entry() -> None:
    folder = find_output_folder()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(CHOSEN_LINE + "\n", encoding="utf-8", newline="\n")
    print(CHOSEN_LINE)


write_entry()
