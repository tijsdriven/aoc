from pathlib import Path

def works(line: str, k: int) -> bool:
    seen = {}
    for i, ch in enumerate(line):
        if ch == "?":
            continue
        col = i % k

        if col not in seen:
            seen[col] = ch
        if seen[col] != ch:
            return False
    return True   # got through the whole line without a conflict


def shortest(line: str) -> int:
    for k in range(1, len(line) + 1):
        if works(line, k):
            return k
    return 0


def part1(text: str) -> int:
    total = 0
    for line in text.splitlines():
        total += shortest(line)
    return total

if __name__ == "__main__":
    file = Path(__file__).parent / ".." / ".." / "input" / "2026" / "day04" / "part1.txt"
    print(part1(file.read_text()))
    print(part1(file.read_text().replace("\n", "")))