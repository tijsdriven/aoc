from pathlib import Path

import pytest
from .solution import part1, part2

def test_part1():
    file = Path(__file__).parent / ".." / ".." / "input" / "2026" / "day01" / "example.txt"
    assert part1(file) == 186276

def test_part2():
    file = Path(__file__).parent / ".." / ".." / "input" / "2026" / "day01" / "example.txt"
    assert part2(file) == 193050