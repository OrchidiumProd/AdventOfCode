import argparse
import importlib
import sys

from adventofcode.utils import ROOT, read_input


def main() -> None:
    parser = argparse.ArgumentParser(description="Lance un jour de l'Advent of Code")
    parser.add_argument("day", type=int, help="numéro du jour")
    parser.add_argument("mode", nargs="?", choices=["day", "test"], default="day")
    parser.add_argument("--year", type=int, default=2026)
    args = parser.parse_args()

    if args.mode == "test":
        import pytest

        test_file = ROOT / "tests" / f"y{args.year}" / f"test_day{args.day:02d}.py"
        sys.exit(pytest.main([str(test_file)]))

    name = f"adventofcode.y{args.year}.day{args.day:02d}"
    try:
        module = importlib.import_module(name)
    except ModuleNotFoundError as e:
        if e.name != name:
            raise
        sys.exit(f"Jour {args.day:02d} pas encore écrit")
    try:
        data = read_input(args.year, args.day)
    except FileNotFoundError as e:
        if e.name != name:
            raise
        sys.exit(f"Input manquant : {e.filename}")

    print(f"Partie 1 : {module.part1(data)}")
    print(f"Partie 2 : {module.part2(data)}")
