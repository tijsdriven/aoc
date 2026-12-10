from pathlib import Path

from .day03 import part1

def test_example1():
    example = Path(__file__).parent / "example1.txt"
    assert part1(example.read_text()) == 5

def test_example2():
    example = Path(__file__).parent / "example2.txt"
    assert part1(example.read_text()) == 30