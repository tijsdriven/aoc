from pathlib import Path

def product_of_first_three(data, reverse: False):
    number_count = dict()
    with open(data) as f:
        for line in f:
            number = int(line)
            if number not in number_count:
                number_count[number] = 1
            else:
                number_count[number] += 1
    top_three = sorted(number_count, key=number_count.get, reverse=reverse)[:3]
    return top_three[0] * top_three[1] * top_three[2]

def part1(data) -> int:
    return product_of_first_three(data, reverse=True)

def part2(data) -> int:
    return product_of_first_three(data, reverse=False)

if __name__ == "__main__":
    print(part1(Path(__file__).parent / ".." / ".." / "input" / "2026" / "day01" / "part1.txt"))
    print(part2(Path(__file__).parent / ".." / ".." / "input" / "2026" / "day01" / "part1.txt"))
