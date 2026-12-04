import sys


def read_file(filename: str) -> list[str]:
    with open(file=filename) as f:
        return f.read().splitlines()


def min_instructions(barcode: str) -> int:
    for p in range(1, len(barcode) + 1):
        seen: dict[int, str] = {}
        valid = True
        for i, color in enumerate(barcode):
            if color == "?":
                continue
            residue: int = i % p
            if residue in seen and seen[residue] != color:
                valid = False
                break
            seen[residue] = color
        if valid:
            return p


def part1(filename: str = "input.txt") -> int:
    barcodes = read_file(filename)
    counter = 0
    for barcode in barcodes:
        counter += min_instructions(barcode)

    return counter


def part2(filename: str = "input.txt") -> int:
    barcode: str = "".join(read_file(filename))
    return min_instructions(barcode)


if __name__ == "__main__":
    filename: str = sys.argv[1]
    print("Part 1:", part1(filename))
    print("Part 2:", part2())
