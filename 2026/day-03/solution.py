import sys


def read_file(filename: str = "input.txt") -> list[str]:
    with open(file=filename) as f:
        return f.read().splitlines()


grid: list[str] = read_file(filename="input.txt")
rows: int = len(grid)
columns: int = len(grid[0])


def is_square(grid: list[str], row: int, col: int, side: int) -> bool:
    return (
        grid[row][col] == "#"
        and grid[row][col + side] == "#"
        and grid[row + side][col] == "#"
        and grid[row + side][col + side] == "#"
    )


def part1() -> int:
    counter: int = 0
    for side in range(1, min(rows, columns)):
        for row in range(rows - side):
            for col in range(columns - side):
                if is_square(grid, row, col, side):
                    counter += 1
    return counter


def part2() -> int:
    counter = 0
    trees: set[tuple[int, int]] = {
        (row, column)
        for row in range(rows)
        for column in range(columns)
        if grid[row][column] == "#"
    }
    for r1, c1 in trees:
        for r2, c2 in trees:
            if r1 == r2 and c1 == c2:
                continue
            dr: int = r2 - r1
            dc: int = c2 - c1
            r3, c3 = r1 - dc, c1 + dr
            r4, c4 = r2 - dc, c2 + dr
            if (r3, c3) in trees and (r4, c4) in trees:
                counter += 1

    return counter // 4


if __name__ == "__main__":
    filename: str = sys.argv[1]
    print("Part 1:", part1())
    print("Part 2:", part2())
