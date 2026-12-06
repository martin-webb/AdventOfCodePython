from collections import defaultdict, deque
from collections.abc import Callable
from functools import partial
from io import StringIO
from pathlib import Path
from time import time

YEAR = 2026
DAY = 6
NAME = "Obscured Airfield"

PRINT_GRAPHVIZ = False

Coord = tuple[int, int]
Adjacencies = dict[str, set[str]]


def to_graphviz(
    adjacencies: Adjacencies,
    colours: dict[str, str] | None = None
) -> str:
    """
    Yep, visualising the input structure is super useful for Advent of Code.
    """
    buf = StringIO()

    buf.write("digraph G {\n")

    if colours:
        buf.write("\n")
        for name, fillcolor in colours.items():
            buf.write(f"\t{name} [style=filled fillcolor={fillcolor} fontcolor=white]\n")  # noqa: E501
        buf.write("\n")

    for k, V in adjacencies.items():
        for v in V:
            buf.write(f"\t{k} -> {v}\n")

    buf.write("}")

    return buf.getvalue()


def parse_input(input: str) -> Adjacencies:
    adjacencies = defaultdict(set)

    for line in input.strip().splitlines():
        a, B = line.split("-")
        for b in B.split(","):
            adjacencies[a].add(b)
            adjacencies[b].add(a)

    return adjacencies


def find_corners(adj: Adjacencies) -> set[str]:
    return set(a for a, B in adj.items() if len(B) == 2)


def shortest_distances_from(adj: Adjacencies, src: str) -> dict[str, int]:
    distances = {}

    seen = set([src])

    q = deque([(src, 0)])
    while q:
        current, distance = q.popleft()

        distances[current] = distance

        for neighbour in adj[current]:
            if neighbour not in seen:
                seen.add(neighbour)
                q.append((neighbour, distance+1))

    return distances


def grid_info(
    adj: Adjacencies,
    corners: set[str]
) -> tuple[str, tuple[str, str], int]:
    p1, p2, p3, p4 = list(corners)
    distances_from_p1 = shortest_distances_from(adj, p1)

    # Adjacent corners
    if distances_from_p1[p2] == distances_from_p1[p3]:
        adjacent = (p2, p3)
    elif distances_from_p1[p2] == distances_from_p1[p4]:
        adjacent = (p2, p4)
    elif distances_from_p1[p3] == distances_from_p1[p4]:
        adjacent = (p3, p4)

    # Either adjacent point from whichever corner is our p1 gives us the size
    # XXX: Assuming same width and height
    size = distances_from_p1[adjacent[0]] + 1
    return (p1, adjacent, size)


def grid_coordinates(
    distance_from_a: int,
    distance_from_b: int,
    grid_size: int
) -> Coord:
    L = grid_size - 1
    x = (L + distance_from_a - distance_from_b) // 2
    y = (distance_from_a + distance_from_b - L) // 2
    return x, y


def determine_coordinate_mapping(
    relative: dict[str, Coord],
    known: dict[str, Coord]
) -> Callable[[int, int], Coord]:
    """
    Known coords by node
    Relative coords by node
    """
    # Eights ways to map one
    orientations = [
        lambda x, y: (x, y),    # Identity
        lambda x, y: (-y, x),   # Rotate 90
        lambda x, y: (-x, -y),  # Rotate 180
        lambda x, y: (y, -x),   # Rotate 270
        lambda x, y: (-x, y),   # Reflection X
        lambda x, y: (x, -y),   # Reflection Y
        lambda x, y: (y, x),    # Reflection across diagonal
        lambda x, y: (-y, -x),  # Reflection across other diagonal
    ]

    fixed = list(known)[0]
    matches = []

    for orientation in orientations:
        x, y = orientation(*relative[fixed])

        dx = known[fixed][0] - x
        dy = known[fixed][1] - y

        def mapping(
            x: int,
            y: int,
            orientation: Callable[[int, int], Coord] = orientation,
            dx: int = dx,
            dy: int = dy
        ) -> Coord:
            x, y = orientation(x, y)
            return x + dx, y + dy

        if all(
            mapping(*relative[node]) == coords
            for node, coords in known.items()
        ):
            matches.append(mapping)

    if len(matches) != 1:
        raise ValueError(f"Expected one mapping, found {len(matches)}")

    return matches[0]


def part1(input: str) -> str | None:
    adjacencies = parse_input(input)
    corners = find_corners(adjacencies)

    if PRINT_GRAPHVIZ:
        print(to_graphviz(adjacencies))
        return None

    # We *could* store a BFS distance map for each corner and then intersect
    # the maps to find the single point with the same distance in all, however
    # we don't actually need to track one map per corner. Instead we can build
    # a single map starting from any corner, then for all other corners, for
    # each new distance we encounter, if it matches we keep it, otherwise we
    # discard it completely.
    # For a random starting point, if our next corner is adjacent then we'll
    # filter out everything outside the triangle between the adjacent points
    # and the center, however if the next corner is diagonal these would filter
    # out everything except for the actual center point.
    # This leaves us with a single distance entry at the end (and possibly
    # after the second step!).
    # Relies on bidirectional graph so every node is reachable from everywhere
    # else.
    distances: dict[str, int] = {}
    for i, corner in enumerate(corners):
        latest = shortest_distances_from(adjacencies, corner)
        for a, distance in latest.items():
            if i == 0:
                distances[a] = distance
            else:
                if a in distances and distances[a] != distance:
                    del distances[a]

    center = list(distances.keys())[0]
    return center


def part2(
    input: str,
    target_light_id: str,
    known: dict[str, Coord]
) -> str | None:
    adjacencies = parse_input(input)
    corners = find_corners(adjacencies)

    if PRINT_GRAPHVIZ:
        print(to_graphviz(adjacencies, colours={
            "1": "Tomato",
            "2": "YellowGreen",
            "3": "MediumAquamarine",
            target_light_id: "MediumOrchid"
        }))
        return None

    # Determine width
    corner, adjacent, size = grid_info(adjacencies, corners)
    a, b = corner, adjacent[0]  # Either one of the two is fine

    distances_from_a = shortest_distances_from(adjacencies, a)
    distances_from_b = shortest_distances_from(adjacencies, b)

    coordinates_by_node = {
        node: grid_coordinates(
            distances_from_a[node],
            distances_from_b[node],
            size
        )
        for node in adjacencies.keys()
    }
    # Determine a single corner points coords

    relative = {node: coordinates_by_node[node] for node in known}
    relative.update({target_light_id: coordinates_by_node[target_light_id]})

    mapping = determine_coordinate_mapping(relative, known)
    coords = mapping(*relative[target_light_id])
    result = ",".join([str(n) for n in coords])
    return result


def main() -> None:
    for (label, filename, func, expected) in (
        ("Part 1", "inputs/day06_example.txt", part1, "6"),
        ("Part 1", "inputs/day06_full.txt", part1, "538"),
        (
            "Part 2",
            "inputs/day06_example.txt",
            partial(
                part2,
                target_light_id="7",
                known={"1": (11, 20), "2": (10, 22), "3": (12, 20)},
            ),
            "12,22"
            ),
        (
            "Part 2",
            "inputs/day06_full.txt",
            partial(
                part2,
                target_light_id="2026",
                known={"1": (47, 30), "2": (29, 59), "3": (56, 35)}
            ),
            "41,52"
        ),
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
