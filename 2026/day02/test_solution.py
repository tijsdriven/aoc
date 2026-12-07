from pathlib import Path

import pytest
from .day02 import part1

def test_part1():
    file = Path(__file__).parent / ".." / ".." / "input" / "2026" / "day02" / "example.txt"
    expected = [11, 30, 35]
    for i, line in enumerate(open(file)):
        assert part1(line.strip()) == expected[i]