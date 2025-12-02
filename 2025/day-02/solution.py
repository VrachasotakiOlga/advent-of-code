import sys


def read_input(filename: str) -> list[str]:
    with open(filename, mode="r") as f:
        return f.read().split(",")


def define_ranges(ranges: list[str]) -> list[list[str]]:
    bounds = []
    for range_str in ranges:
        bounds.append(range_str.split("-"))

    return bounds


def is_invalid(number: str) -> bool:
    if len(number) % 2 != 0:
        return False

    mid = len(number) // 2
    return number[0:mid] == number[mid:]


def part1(bounds: list[list[str]]) -> int:
    return sum(
        i
        for bound in bounds
        for i in range(int(bound[0]), int(bound[1]) + 1)
        if is_invalid(str(i))
    )


def is_invalid2(number: str) -> bool:
    n = len(number)
    for i in range(1, n // 2 + 1):
        if n % i == 0:
            pattern = number[0:i]
            times = n // i
            if pattern * times == number:
                return True

    return False


def part2(bounds: list[list[str]]) -> int:
    return sum(
        i
        for bound in bounds
        for i in range(int(bound[0]), int(bound[1]) + 1)
        if is_invalid2(str(i))
    )


if __name__ == "__main__":
    filename = sys.argv[1]
    ranges = read_input(filename)
    bounds = define_ranges(ranges)
    print("Part1 Solution is:", part1(bounds))
    print("Part2 Solution is:", part2(bounds))
