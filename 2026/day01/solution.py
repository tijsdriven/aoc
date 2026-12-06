from pathlib import Path

def part1(data) -> int:
    result = 0
    number_count = dict()
    with open(data) as f:
        for line in f:
            # print(int(line))
            number = int(line)
            if number not in number_count:
                number_count[number] = 1
            else:
                number_count[number] += 1


if __name__ == "__main__":
    here = Path(__file__).parent
    data = (here / "example.txt")
    print(part1(data))