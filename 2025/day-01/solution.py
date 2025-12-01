import sys


def read_input(filename: str) -> list[str]:
    with open(filename, mode="r") as file:
        return file.read().splitlines()


def part1(start: int, directions: list[str]) -> int:
    zero_count = 0
    curr_position = start

    for dir in directions:
        direction = dir[0]
        value = int(dir[1:])

        if direction == "L":
            position = (curr_position - value) % 100
        else:
            position = (curr_position + value) % 100

        curr_position = position
        if position == 0:
            zero_count += 1

    return zero_count


def part2(start: int, directions: list[str]) -> int:
    zero_count = 0
    current_pos = start

    for dir in directions:
        rotations, remain = divmod(int(dir[1:]), 100)
        zero_count += rotations

        if dir[0] == "R":
            if current_pos + remain >= 100:
                zero_count += 1
            current_pos = (current_pos + remain) % 100
        else:
            if current_pos and current_pos - remain <= 0:
                zero_count += 1
            current_pos = (current_pos - remain) % 100

    return zero_count


if __name__ == "__main__":
    filename = sys.argv[1]
    print("Part 1:", part1(50, read_input(filename)))
    print("Part 2:", part2(50, read_input(filename)))
