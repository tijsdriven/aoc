from pathlib import Path


def _locate_trees(lines):
    trees = set()
    for r, line in enumerate(lines):
        for c, ch in enumerate(line):
            if ch == "#":
                trees.add((r, c))

    return trees


def part1(text: str) -> int:
    lines = text.splitlines()
    trees = _locate_trees(lines)

    squares = 0
    cols = len(lines[0])
    for (r, c) in trees:
        for i in range(1, cols):
            if (r, c) in trees and (r, c + i) in trees and (r + i, c) in trees and (r + i, c + i) in trees:
                squares += 1

    return squares


def part2(text: str) -> int:
    lines = text.splitlines()
    trees = _locate_trees(lines)

    squares = 0
    for (r1, c1) in trees:
        for (r2, c2) in trees:
            if (r1, c1) == (r2, c2):
                continue
            dr = r2 - r1
            dc = c2 - c1
            wr, wc = dc, -dr
            if (r1 + wr, c1 + wc) in trees and (r2 + wr, c2 + wc) in trees:
                squares += 1

    return squares / 4


if __name__ == "__main__":
    file = Path(__file__).parent / ".." / ".." / "input" / "2026" / "day03" / "part1.txt"
    print(part1(file.read_text()))
    print(part2(file.read_text()))
