from pathlib import Path

from .day03 import part1, part2

def test_example1():
    example = Path(__file__).parent / "example1.txt"
    assert part1(example.read_text()) == 5

def test_example2():
    example = Path(__file__).parent / "example2.txt"
    assert part1(example.read_text()) == 30

def test_example3():
    example = Path(__file__).parent / "example3.txt"
    assert part2(example.read_text()) == 1

def test_example4():
    example = Path(__file__).parent / "example4.txt"
    assert part2(example.read_text()) == 1

def test_example5():
    example = Path(__file__).parent / "example5.txt"
    assert part2(example.read_text()) == 1

def test_example6():
    example = Path(__file__).parent / "example6.txt"
    assert part2(example.read_text()) == 1

def test_example7():
    example = Path(__file__).parent / "example7.txt"
    assert part2(example.read_text()) == 6

def test_example8():
    example = Path(__file__).parent / "example8.txt"
    assert part2(example.read_text()) == 6

def test_example9():
    example = Path(__file__).parent / "example9.txt"
    assert part2(example.read_text()) == 5

def test_example10():
    example = Path(__file__).parent / "example10.txt"
    assert part2(example.read_text()) == 196