from itertools import combinations
from pathlib import Path
from time import time

YEAR = 2026
DAY = 3
NAME = "Foggy Forest"


def parse_map(s: str) -> set[tuple[int, int]]:
    coords: set[tuple[int, int]] = set()

    for y, line in enumerate(s.strip().split("\n")):
        for x, char in enumerate(line):
            if char == "#":
                coords.add((x, y))

    return coords


def count_trees(coords: set[tuple[int, int]], allow_rotations: bool) -> int:
    total = 0
    seen = set()

    for (p1, p2) in combinations(coords, 2):
        # Added to support a part 1 solution that uses the same approach as
        # part 2, but with more constraints.
        if not allow_rotations:
            if not p1[1] == p2[1]:
                continue

        p1, p2 = sorted([p1, p2], key=lambda t: (t[1], t[0]))

        delta = (p2[0] - p1[0], p2[1] - p1[1])

        # Clockwise/right-hand turn
        p3 = (p2[0] + delta[1], p2[1] - delta[0])
        p4 = (p1[0] + delta[1], p1[1] - delta[0])

        if p3 in coords and p4 in coords:
            key = tuple(sorted([p1, p2, p3, p4]))
            if key not in seen:
                total += 1
            seen.add(key)

    return total


def part1(input: str) -> int:
    coords = parse_map(input.strip())
    total = count_trees(coords, allow_rotations=False)
    return total


def part2(input: str) -> int:
    coords = parse_map(input.strip())
    total = count_trees(coords, allow_rotations=True)
    return total


def main() -> None:
    for (label, filename, func, expected) in (
        ("Part 1", "inputs/day03_part1_example1.txt", part1, 5),
        ("Part 1", "inputs/day03_part1_example2.txt", part1, 30),
        ("Part 1", "inputs/day03_full.txt", part1, 366),
        ("Part 1", "inputs/day03_part2_example1.txt", part2, 6),
        ("Part 1", "inputs/day03_part2_example2.txt", part2, 6),
        ("Part 1", "inputs/day03_part2_example3.txt", part2, 5),
        ("Part 1", "inputs/day03_part2_example4.txt", part2, 196),
        ("Part 1", "inputs/day03_full.txt", part2, 1696),
    ):
        path = Path(__file__).parent / filename
        with open(path) as f:
            contents = f.read()

        t1 = time()
        result = func(contents)
        t2 = time()

        print(f"{label} [{filename}]:", result, f"({(t2-t1)*1000.0:.3f}ms)",
              "\u2B50"
              if expected and result == expected and "_full" in filename
              else "")

        if expected is not None:
            assert result == expected


if __name__ == "__main__":
    main()
