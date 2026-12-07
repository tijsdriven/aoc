from pathlib import Path

import pytest
from .solution import part1

def test_solution():
    file = Path(__file__).parent / ".." / ".." / "input" / "2026" / "day01" / "example.txt"
    assert part1(file) == 186276