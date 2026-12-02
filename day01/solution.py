"""Starter solution for Advent of Code 2026, Day 1."""

from pathlib import Path


INPUT_PATH = Path(__file__).with_name("input.txt")


def solve_part_one(raw_input: str) -> int | str:
    """Return the answer for part one."""
    # Replace this placeholder with the puzzle logic.
    return "TODO"


def solve_part_two(raw_input: str) -> int | str:
    """Return the answer for part two."""
    # Replace this placeholder with the puzzle logic.
    return "TODO"


def main() -> None:
    if not INPUT_PATH.exists():
        raise SystemExit(f"Add your personal puzzle input at {INPUT_PATH}")

    raw_input = INPUT_PATH.read_text(encoding="utf-8").strip()
    print(f"Part 1: {solve_part_one(raw_input)}")
    print(f"Part 2: {solve_part_two(raw_input)}")


if __name__ == "__main__":
    main()
