from collections import Counter

PATTERN = "roygbv"


def distance(current: str, target: str):
    current_index = PATTERN.index(current)
    target_index = PATTERN.index(target)

    return (target_index - current_index) % len(PATTERN) or len(PATTERN)


def part1(program: str):
    current = "r"
    total = 0

    for instruction in program:
        total += distance(current, instruction)
        current = instruction

    return total


def part2(program: str):
    remaining: Counter[str] = Counter[str](program)

    current = "r"
    total = 0

    for _ in range(len(program)):
        best_color = None
        best_distance = 0

        # Look at every color we still have left.
        for color in PATTERN:
            if remaining[color] == 0:
                continue

            d = distance(current, color)
            if d > best_distance:
                best_distance = d
                best_color = color

        # Use the best one.
        total += best_distance
        remaining[best_color] -= 1
        current = best_color

    return total


program = open("input.txt").read().strip()
print("Part 1:", part1(program))
print("Part 2:", part2(program))
