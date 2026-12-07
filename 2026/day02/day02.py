from pathlib import Path

def part1(line: str) -> int:

    return 0

if __name__ == "__main__":
    file = Path(__file__).parent / ".." / ".." / "input" / "2026" / "day02" / "example.txt"
    expected = [11, 30, 35]
    for i, line in enumerate(open(file)):
        assert part1(line.strip()) == expected[i]