from pathlib import Path


def _calculate_distance(line):
    waypoints = "roygbv"
    distance = 0
    for i, letter in enumerate(line):
        if i == 0:
            previous_letter = "r"
        else:
            previous_letter = line[i - 1]

        added_distance = (waypoints.index(letter) - waypoints.index(previous_letter)) % 6
        if added_distance == 0:
            added_distance += 6

        distance += added_distance

    return distance
    pass

def part1(line: str) -> int:
    return _calculate_distance(line)

def part2(line: str) -> int:
    ordered = {c: i for i, c in enumerate("rvbgyo")}
    line = sorted(line, key=ordered.get)
    return _calculate_distance(line)

if __name__ == "__main__":
    file = Path(__file__).parent / ".." / ".." / "input" / "2026" / "day02" / "part1.txt"
    print(part1(open(file).read().strip()))
    print(part2(open(file).read().strip()))
