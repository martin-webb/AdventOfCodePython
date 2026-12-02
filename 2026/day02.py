from itertools import pairwise, product
from pathlib import Path
from time import time

YEAR = 2026
DAY = 2
NAME = "Fulminating Farmland"

WAYPOINTS = list("roygbv")


def compute_distances(waypoints: list[str]) -> dict[tuple[str, str], int]:
    distances = {}

    for (src, dst) in product(waypoints, waypoints):
        i = waypoints.index(src)
        j = waypoints.index(dst)
        num_steps = (j - i) if i < j else j - i + len(waypoints)
        distances[(src, dst)] = num_steps

    return distances


def part1(input: str) -> int:
    program = list(input.strip())
    distances = compute_distances(WAYPOINTS)
    waypoints = ["r"] + program
    result = sum([distances[(a, b)] for a, b in pairwise(waypoints)])
    return result


def part2(input: str) -> int:
    program = list(input.strip())
    distances = compute_distances(WAYPOINTS)

    total = 0
    src = "r"

    remaining = set(program)
    while remaining:
        candidates = {a: b
                      for a, b in distances.items()
                      if a[0] == src and a[1] in remaining
                      }
        longest_move = sorted(candidates.items(), key=lambda item: -item[1])[0]

        dst, distance = longest_move[0][1], longest_move[1]

        src = dst
        total += distance + ((program.count(dst) - 1) * len(WAYPOINTS))

        remaining.remove(dst)

    return total


def main() -> None:
    for (label, filename, func, expected) in (
        ("Part 1", "inputs/day02_part1_example1.txt", part1, 16),
        ("Part 1", "inputs/day02_part1_example2.txt", part1, 11),
        ("Part 1", "inputs/day02_part1_example3.txt", part1, 30),
        ("Part 1", "inputs/day02_part1_example4.txt", part1, 35),
        ("Part 1", "inputs/day02_full.txt", part1, 3773),
        ("Part 1", "inputs/day02_part2_example1.txt", part2, 32),
        ("Part 1", "inputs/day02_part2_example2.txt", part2, 33),
        ("Part 1", "inputs/day02_part2_example3.txt", part2, 55),
        ("Part 1", "inputs/day02_part2_example4.txt", part2, 103),
        ("Part 1", "inputs/day02_full.txt", part2, 6151),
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
