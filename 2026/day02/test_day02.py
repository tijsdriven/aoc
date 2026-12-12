from .day02 import part1, part2

def test_example1():
    assert part1('roygbv') == 11

def test_example2():
    assert part1('vbgyor') == 30

def test_example3():
    assert part1('vvvvvv') == 35

def test_part2_example1():
    assert part2('vrvbvg') == 33

def test_part2_example2():
    assert part2('groovyyoyo') == 55

def test_part2_example3():
    assert part2('roygbvroygbvroygbv') == 103