from .day05 import part1, press

def test_press_number():
    assert press("9", 0) == 9
    assert press("9", 1) == 19
    assert press("3", 0) == 3
    assert press("3", 4) == 43

def test_press_multiply():
    assert press("*11", 0) == 0
    assert press("*11", 123) == 1353

def test_press_div():
    assert press("/7", 118) == 16
    assert press("/7", 16) == 2

def test_press_replace():
    assert press("1->8", 101) == 808
    assert press("0->8", 0) == 8

def test_press_oct():
    assert press("oct", 123) == 173
    assert press("oct", 173) == 255

def test_press_bksp():
    assert press("bksp", 26) == 2
    assert press("bksp", 2) == 0
    assert press("bksp", 12) == 1

def test_press_overflow():
    assert press("*2", 4096) == 8192
    assert press("*2", 8192) == 8192


def test_example1():
    assert part1("[9] [*9] [/2] [1->9] [oct] [bksp]") == 35332647