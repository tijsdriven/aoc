from pathlib import Path

from .day04 import part1

def test_example1():
    assert part1("rgbrgbrgbr") == 3

def test_example2():
    assert part1("?rv") == 2

def test_example3():
    assert part1("o??v???y") == 5

def test_example4():
    assert part1("??bg?v??") == 4

def test_example5():
    assert part1("??b?????") == 1

def test_example6():
    assert part1("???") == 1


def test_example_file():
    file = Path(__file__).parent / "example.txt"
    assert part1(file.read_text()) == 16
