from pathlib import Path
from time import time

YEAR = 2026
DAY = 4
NAME = "Perilous Pier"


def min_period(s: str) -> int:
    known = [(i, c) for i, c in enumerate(s) if c != "?"]

    for n in range(1, len(s)+1):
        instructions: list[str | None] = [None] * n
        for i, c in known:
            j = i % n
            if instructions[j] not in (None, c):
                break
            instructions[j] = c
        else:
            return n

    raise RuntimeError("Failed to find min period")


def part1(input: str) -> int:
    barcodes = input.strip().split()
    result = sum([min_period(barcode) for barcode in barcodes])
    return result


def part2(input: str) -> int:
    barcode = "".join(input.strip().splitlines())
    result = min_period(barcode)
    return result


def main() -> None:
    for (label, filename, func, expected) in (
        ("Part 1", "inputs/day04_part1_example.txt", part1, 16),
        ("Part 1", "inputs/day04_full.txt", part1, 7909),
        ("Part 2", "inputs/day04_part2_example.txt", part2, 16),
        ("Part 2", "inputs/day04_full.txt", part2, 1989),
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
