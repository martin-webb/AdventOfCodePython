from math import isqrt
from pathlib import Path
from time import time


YEAR = 2026
DAY = 8
NAME = "Word Pass"


def parse_input(s: str) -> tuple[str, int, int]:
    lines = s.strip().splitlines()
    seed = lines[0].split("Seed: ")[1]
    start = int(lines[1].split("Password start: ")[1])
    length = int(lines[2].split("Password length: ")[1])
    return seed, start, length


def source_index(n: int, m: int) -> int:
    if m < 2 or n < 0:
        raise ValueError("Requires m >= 2 and n >= 0")

    while n >= m:
        g = (1 + isqrt(8 * (n - m) + 1)) // 2
        n = m + (g - 1) * (g + 4) // 2 - n

    return n


def character_at(original: str, n: int) -> str:
    return original[source_index(n, len(original))]


def part1(input: str) -> str:
    seed, start, length = parse_input(input)
    chars = "".join([character_at(seed, i)
                     for i in range(start-1, start+length-1)])
    return "".join(chars)


def part2(input: str) -> str:
    seed, start, length = parse_input(input)
    start += 100000000000000
    chars = "".join([character_at(seed, i)
                     for i in range(start-1, start+length-1)])
    return "".join(chars)


def main() -> None:
    for (label, filename, func, expected) in (
        ("Part 1", "inputs/day08_example.txt", part1, "dceacbed"),
        ("Part 1", "inputs/day08_full.txt", part1, "jbcdhvdfvbcdfnjb"),
        ("Part 2", "inputs/day08_example.txt", part2, "edebcaac"),
        ("Part 2", "inputs/day08_full.txt", part2, "fdhvnjbbvfnjbcdh"),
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
