import re
from pathlib import Path


def press(button: str, value: int) -> int:
    if button.isdigit():
        if value == 0:
            return int(button)
        else:
            return int(f"{value}{button}")
    elif button[1:].isdigit():
        if button[0] == "*":
            return value * int(button[1:])
        if button[0] == "/":
            return value // int(button[1:])
    elif button.find("->") > 0:
        original = button.split("->")[0]
        replacement = button.split("->")[1]
        return int(str(value).replace(original, replacement))
    elif button == "oct":
        if value != 0:
            return int(str(oct(value)).lstrip("0o"))
    elif button == "bksp":
        return value // 10
    return value


def part1(buttons: str) -> int:
    options = re.findall(r"\[(.*?)\]", buttons)

    round_one = {0}
    for button in options:
        result = press(button, 0)
        if result > 0:
            round_one.add(result)

    round_two = set()
    for button in options:
        for value in round_one:
            result = press(button, value)
            if result > 0:
                round_two.add(result)

    reachable = set()
    for button in options:
        for value in round_two:
            result = press(button, value)
            if result > 0:
                reachable.add(result)

    return sum(reachable)


if __name__ == "__main__":
    file = Path(__file__).parent / ".." / ".." / "input" / "2026" / "day05" / "part1.txt"
    print(part1(file.read_text()))