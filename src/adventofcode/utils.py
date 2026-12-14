from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def read_input(year: int, day: int) -> str:
    return (ROOT / "inputs" / str(year) / f"day{day:02d}.txt").read_text().rstrip("\n")
