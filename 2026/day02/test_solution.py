from pathlib import Path

import pytest
from .day02 import part1

def test_example1():
    assert part1('roygbv') == 11

def test_example2():
    assert part1('vbgyor') == 30

def test_example3():
    assert part1('vvvvvv') == 35