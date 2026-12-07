from pathlib import Path

def part1(line: str) -> int:
    waypoints = ['r', 'o', 'y', 'g', 'b', 'v']

    distance = 0
    for i, letter in enumerate(line):
        if waypoints.index(letter) == waypoints.index(line[i-1]):
            previous = 6
        else:
            previous = abs(waypoints.index(letter) - waypoints.index(line[i-1]) % 6)

        distance += previous

        # r 6
        # o 1
        # y 1
        # g 1
        # b 1
        # v 1
        #
        # v 5
        # b 5
        # g 5
        # y 5
        # o 5
        # r 5
        #
        # v 5
        # v 6
        # v 6
        # v 6
        # v 6
        # v 6

        # print(i, letter)
        # print(previous)
        # print(current)

    return distance


    return 1

if __name__ == "__main__":
    file = Path(__file__).parent / ".." / ".." / "input" / "2026" / "day02" / "example.txt"
    expected = [11, 30, 35]
    for i, line in enumerate(open(file)):
        assert part1(line.strip()) == expected[i]