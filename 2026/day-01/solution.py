import sys
from collections import Counter
from math import prod


def read_file(filename: str = "input.txt") -> list[int]:
    with open(file=filename) as f:
        return [int(x) for x in f.read().splitlines()]


def part1(filename: str):
    input = read_file(filename)
    occurences = Counter(input)
    return prod(key for key, _ in occurences.most_common(3))


def part2(filename: str) -> int:
    input: list[int] = read_file(filename)
    occurences: Counter[int] = Counter[int](input)
    return prod(key for key, _ in occurences.most_common()[-3:])


if __name__ == "__main__":
    filename = sys.argv[1]
    print("Part 1:", part1(filename))
    print("Part 2:", part2(filename))
