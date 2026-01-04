import math
import sys
from collections import Counter
from dataclasses import dataclass
from typing import Self

type Box = tuple[int, int, int]


def read_input(filename: str) -> list[Box]:
    result: list[Box] = []
    with open(filename) as f:
        for line in f.readlines():
            x, y, z = line.split(",")
            result.append((int(x), int(y), int(z)))
    return result


def square_distance(box1: Box, box2: Box) -> float:
    x1, y1, z1 = box1
    x2, y2, z2 = box2
    return (x1 - x2) ** 2 + (y1 - y2) ** 2 + (z1 - z2) ** 2


def find_sorted_pairs(boxes: list[Box]) -> list[tuple[int, int]]:
    pairs: list[tuple[int, int]] = []
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            pairs.append((i, j))
    pairs.sort(key=lambda pair: square_distance(boxes[pair[0]], boxes[pair[1]]))
    return pairs


@dataclass
class UnionFind:
    parents: list[int]
    sizes: list[int]

    @classmethod
    def with_size(cls, n: int) -> Self:
        return cls(parents=list(range(n)), sizes=[1] * n)

    def find(self, i: int) -> int:
        if self.parents[i] == i:
            return i
        self.parents[i] = self.find(self.parents[i])
        return self.parents[i]

    def union(self, i: int, j: int) -> bool:
        root_i = self.find(i)
        root_j = self.find(j)
        if root_i != root_j:
            if self.sizes[root_i] < self.sizes[root_j]:
                root_i, root_j = root_j, root_i
            self.parents[root_j] = root_i
            return True
        return False

    def find_all(self) -> list[int]:
        n = len(self.parents)
        return [self.find(i) for i in range(n)]


def main():
    filename = sys.argv[1]
    num_comp = int(sys.argv[2])
    boxes = read_input(filename)
    pairs = find_sorted_pairs(boxes)

    uf = UnionFind.with_size(len(boxes))
    for x, y in pairs[:num_comp]:
        uf.union(x, y)
    counter = Counter(uf.find_all())
    part_1 = math.prod(v for _, v in counter.most_common(3))
    print(part_1)

    uf = UnionFind.with_size(len(boxes))
    last_pair: tuple[int, int] | None = None
    for x, y in pairs:
        if uf.union(x, y):
            last_pair = (x, y)
    assert last_pair is not None
    part2 = boxes[last_pair[0]][0] * boxes[last_pair[1]][0]
    print(part2)


if __name__ == "__main__":
    main()
