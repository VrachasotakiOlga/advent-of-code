import sys


def read_input(filename: str) -> list[list[int]]:
    with open(filename) as f:
        lines = f.read().splitlines()
        return [[int(c) for c in line] for line in lines]


def part1(batteries: list[list[int]]) -> int:
    numbers = []
    for battery in batteries:
        max_num = max(battery[:-1])
        max_pos = battery.index(max_num)
        second_max = max(battery[max_pos + 1 :])

        numbers.append(max_num * 10 + second_max)

    return sum(numbers)


def part2(batteries: list[list[int]]) -> int:
    numbers = []
    for battery in batteries:
        number = 0
        max_pos = -1

        for i in reversed(range(12)):
            digit = max(battery[max_pos + 1 : len(battery) - i])
            max_pos = battery.index(digit, max_pos + 1)
            number = 10 * number + digit

        numbers.append(number)

    return sum(numbers)


if __name__ == "__main__":
    filename = sys.argv[1]
    batteries = read_input(filename)
    print("Part1 Solution is:", part1(batteries))
    print("Part2 Solution is:", part2(batteries))
