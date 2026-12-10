from pathlib import Path

def part1(text: str) -> int:
    lines = text.splitlines()

    trees = set()

    cols = len(lines[0])

    for r, line in enumerate(lines):
        for c, ch in enumerate(line):
            if ch == "#":
                trees.add((r, c))

    squares = 0
    for (r, c) in trees:
        for i in range(1, cols) :
            if (r,c) in trees and (r, c + i) in trees and (r + i, c) in trees and (r + i, c + i) in trees:
                squares += 1

    return squares

if __name__ == "__main__":
    file = Path(__file__).parent / ".." / ".." / "input" / "2026" / "day03" / "part1.txt"
    print(part1(file.read_text()))
