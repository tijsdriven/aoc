import re
from pathlib import Path

def press(button, value: int) -> int:
    return 0

def part1(buttons: str) -> int:

    return 0


if __name__ == "__main__":
    file = Path(__file__).parent / ".." / ".." / "input" / "day05" / "part1.txt"
    print(part1(file.read_text()))