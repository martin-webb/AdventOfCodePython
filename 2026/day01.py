from collections import Counter
from collections.abc import Sequence
from pathlib import Path
from time import time

YEAR = 2026
DAY = 1
NAME = "Dusty Shed"


def prod(x: Sequence) -> int:
    p = 1
    for n in x:
        p *= n
    return p


def part1(input: str) -> int:
    counts = Counter(input.strip().split())
    result = prod([int(c[0]) for c in counts.most_common()[:3]])
    return result


def part2(input: str) -> int:
    counts = Counter(input.strip().split())
    result = prod([int(c[0]) for c in counts.most_common()[:-4:-1]])
    return result


def main() -> None:
    for (label, filename, func, expected) in (
        ("Part 1", "inputs/day01_example.txt", part1, 186276),
        ("Part 1", "inputs/day01_full.txt", part1, 147517440),
        ("Part 1", "inputs/day01_example.txt", part2, 193050),
        ("Part 1", "inputs/day01_full.txt", part2, 333520242),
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
