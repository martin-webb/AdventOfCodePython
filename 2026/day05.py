from collections import deque
import math
from pathlib import Path
import re
from time import time

YEAR = 2026
DAY = 5
NAME = "Rhythmic Factory"


append = re.compile(r"\[([0-9])\]")
multiply = re.compile(r"\[\*([0-9])\]")
divide = re.compile(r"\[\/([0-9])\]")
replace = re.compile(r"\[([0-9])->([0-9])\]")
octal = re.compile(r"\[oct\]")
backspace = re.compile(r"\[bksp\]")


def num_digits(n: int) -> int:
    if n > 0:
        digits = int(math.log10(n)) + 1
    elif n == 0:
        digits = 1
    else:
        digits = int(math.log10(-n)) + 2
    return digits


def solve(
    instructions: list[str],
    max_presses: int | None = None,
    max_digits: int | None = None
) -> int:
    assert ((max_presses is not None) or (max_digits is not None)), \
        "Expected at most one of either max_presses or max_digits"

    seen: set[int] = set()

    q = deque([(0, 0)])
    while q:
        (display, num_presses) = q.popleft()

        # For part 1
        if max_presses is not None and num_presses >= max_presses:
            continue

        for instruction in instructions:
            if m := append.match(instruction):
                nxt = (display * 10) + int(m.group(1))

            elif m := multiply.match(instruction):
                nxt = display * int(m.group(1))

            elif m := divide.match(instruction):
                nxt = display // int(m.group(1))

            elif m := replace.match(instruction):
                nxt = int(str(display).replace(m.group(1), m.group(2)))

            elif octal.match(instruction):
                nxt = int(oct(display)[2:])

            elif backspace.match(instruction):
                nxt = display // 10

            # For part 2
            is_safe = max_digits is None or num_digits(nxt) <= max_digits

            if nxt != 0 and nxt not in seen and is_safe:
                seen.add(nxt)
                q.append((nxt, num_presses+1))

    return sum([s for s in seen])


def part1(input: str) -> int:
    instructions = input.strip().split()
    result = solve(instructions, max_presses=3)
    return result


def part2(input: str) -> int:
    instructions = input.strip().split()
    result = solve(instructions, max_digits=4)
    return result


def main() -> None:
    for (label, filename, func, expected) in (
        ("Part 1", "inputs/day05_example.txt", part1, 4268),
        ("Part 1", "inputs/day05_full.txt", part1, 24972),
        ("Part 2", "inputs/day05_example.txt", part2, 35332647),
        ("Part 2", "inputs/day05_full.txt", part2, 38828852),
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
