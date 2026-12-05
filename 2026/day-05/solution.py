import sys
from dataclasses import dataclass
from itertools import product


def read_file(filename: str) -> list[str]:
    with open(filename) as f:
        return [button.strip("[]") for button in f.read().split()]


@dataclass
class Append:
    number: int


@dataclass
class Multiply:
    multiplier: int


@dataclass
class Divide:
    divisor: int


@dataclass
class Replace:
    old: str
    new: str


@dataclass
class Octal:
    pass


@dataclass
class Backspace:
    pass


type Button = Append | Multiply | Divide | Replace | Octal | Backspace
type Screen = int


def parse_button(value: str) -> Button:
    if value.startswith("*"):
        return Multiply(multiplier=int(value[1:]))
    elif value.startswith("/"):
        return Divide(divisor=int(value[1:]))
    elif "->" in value:
        old, new = value.split(sep="->")
        return Replace(old=old, new=new)
    elif value == "oct":
        return Octal()
    elif value == "bksp":
        return Backspace()
    else:
        return Append(int(value))


def press_button(screen: int, button: Button) -> int:
    match button:
        case Append(value):
            if screen == 0:
                return value
            return screen * 10 + value
        case Multiply(multiplier):
            return screen * multiplier
        case Divide(divisor):
            return screen // divisor
        case Replace(old, new):
            return int(str(screen).replace(old, new))
        case Octal():
            return int(oct(screen)[2:])
        case Backspace():
            return screen // 10


def part1(values: list[str]) -> int:
    available_buttons = [parse_button(value) for value in values]
    reachable: set[int] = {0}
    for length in range(1, 4):
        for sequence in product(available_buttons, repeat=length):
            screen = 0
            for button in sequence:
                screen = press_button(screen, button)
            reachable.add(screen)

    return sum(reachable)


def part2(values: list[str]) -> int:
    available_buttons = [parse_button(value) for value in values]
    already_found = {0}
    numbers_to_explore = {0}

    while numbers_to_explore:
        found_this_round = set[int]()

        for screen in numbers_to_explore:
            for button in available_buttons:
                result = press_button(screen, button)

                if result <= 9999 and result not in already_found:
                    found_this_round.add(result)

        already_found.update(found_this_round)
        numbers_to_explore = found_this_round

    return sum(already_found)


def main() -> None:
    filename: str = sys.argv[1]
    values: list[str] = read_file(filename)

    print(f"Part 1: {part1(values)}")
    print(f"Part 2: {part2(values)}")


if __name__ == "__main__":
    main()
