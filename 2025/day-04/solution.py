from collections.abc import Generator

type Point = tuple[int, int]
type Grid = list[list[bool]]


def read_input(filename: str) -> Grid:
    with open(filename) as f:
        return [[char == "@" for char in line] for line in f.read().splitlines()]


DIRECTIONS = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, -1), (-1, 1)]


def get_neighbors(grid: Grid, point: Point) -> Generator[Point]:
    x, y = point
    m = len(grid)
    n = len(grid[0])
    if not (0 <= x < m and 0 <= y < n):
        raise ValueError("Input point out of bounds")

    for dx, dy in DIRECTIONS:
        xx = x + dx
        yy = y + dy
        if 0 <= xx < m and 0 <= yy < n:
            yield (xx, yy)


def is_accessible(grid: Grid, point: Point) -> bool:
    return sum(grid[x][y] for x, y in get_neighbors(grid, point)) < 4


def find_accessible_papers(grid: Grid) -> Generator[Point]:
    m = len(grid)
    n = len(grid[0])
    return (
        (i, j)
        for i in range(m)
        for j in range(n)
        if grid[i][j] and is_accessible(grid, (i, j))
    )


def count_accessible_papers(grid: Grid) -> int:
    return sum(1 for _ in find_accessible_papers(grid))


def remove_papers(grid: Grid) -> Generator[int]:
    while papers := list(find_accessible_papers(grid)):
        yield len(papers)
        for x, y in papers:
            grid[x][y] = False


if __name__ == "__main__":
    grid = read_input("input.txt")
    print("Part 1 Solution: ", count_accessible_papers(grid))
    print("Part 2 Solution: ", sum(remove_papers(grid)))
