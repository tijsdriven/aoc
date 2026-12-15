import re
from pathlib import Path


def press(button: str, value: int) -> int:
    result = value
    if button.isdigit():
        if value == 0:
            result = int(button)
        else:
            result = int(f"{value}{button}")
    elif button[1:].isdigit():
        if button[0] == "*":
            result = value * int(button[1:])
        if button[0] == "/":
            result = value // int(button[1:])
    elif button.find("->") > 0:
        original = button.split("->")[0]
        replacement = button.split("->")[1]
        result = int(str(value).replace(original, replacement))
    elif button == "oct":
        if value != 0:
            result = int(str(oct(value)).lstrip("0o"))
    elif button == "bksp":
        result = value // 10

    return value if result > 9999 else result


def part1(buttons: str) -> int:
    buttons = re.findall(r"\[(.*?)\]", buttons)

    seen = {0}
    frontier = {0}
    while frontier:
        new = set()
        for value in frontier:
            for button in buttons:
                result = press(button, value)
                if result not in seen:
                    new.add(result)
        seen |= new
        frontier = new

    return sum(seen)


if __name__ == "__main__":
    file = Path(__file__).parent / ".." / ".." / "input" / "2026" / "day05" / "part1.txt"
    print(part1(file.read_text()))
