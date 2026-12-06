import time
from collections import Counter, defaultdict, deque
from pathlib import Path

input_file = Path(__file__).parent / "input.txt"
input_str = input_file.read_text()

t1 = time.perf_counter_ns()


def _parse_input_old_debug(input_text: str) -> list[tuple[int, int]]:
    connections = []
    for l in input_text.split():
        first, rest = l.split("-", maxsplit=1)
        for other in rest.split(","):
            connections.append((int(first), int(other)))
            # TODO: good idea?
            connections.append((int(other), int(first)))
            # TODO: or maybe sort tuple items before insert?
    return sorted(connections)


def _parse_input(input_text: str) -> dict[int, list[int]]:
    result = defaultdict(list)
    for line in input_text.split():
        first, rest = line.split("-", maxsplit=1)
        id1 = int(first)
        for other in rest.split(","):
            id2 = int(other)
            result[id1].append(id2)
            result[id2].append(id1)
    return dict(result)


def solve_part1(program: str) -> int:
    connections = _parse_input_old_debug(program)
    # print(connections)
    c = Counter(el[0] for el in connections)
    # print(c)
    cc = Counter(c.values())
    print(cc)  # Prints: Counter({4: 1521, 3: 156, 2: 4})
    # => 4 points with 2 connections, 156 points with 3, and 1521 with 4
    # => implies 41x41 dense square grid
    # print(len(connections))
    # print(len(set(connections)))
    # => input fills grid without duplicates
    # => every connection shows up EXACTLY once

    # OK, so solving the puzzle without these constraints is insanely hard.
    # but with these constraints, it becomes:
    # - find the 4 corners (ID's with only 2 connections)
    # - find the ID furthest distance away from all 4

    # TODO: FIXME: bad way to find corners
    # corners_shit1 = [el[0] for el in c.most_common()[-4:]]
    # print(corners_shit1)
    # less garbo:
    # corners_shit2 = [el[0] for el in c.items() if el[1] == 2]
    # print(corners_shit2)

    # kind of dijkstra here?
    # just plain BFS would be enough, all distances are 1
    neighbours_lookup = _parse_input(program)
    # corners, but less retarded
    corners = sorted(
        id for id, neighbours in neighbours_lookup.items() if len(neighbours) == 2
    )
    # print(corners)

    # BFS time
    visited: set[int] = set(corners)
    queue = deque(corners)

    # order = []
    # We don't give a fuck about the BFS results, only what node is visited last
    last_node = corners[0]

    while queue:
        # if len(queue) < 10:  # very useful debug to see that last steps are correct!
        #     print(queue)
        node = queue.popleft()
        # order.append(node)
        last_node = node
        for n in neighbours_lookup[node]:
            if n not in visited:
                visited.add(n)
                queue.append(n)

    # print(order[-5:])
    # print(last_node)

    return last_node


def solve_part2(program: str) -> int:
    return 0


part01 = solve_part1(input_str)
part02 = solve_part2(input_str)

t2 = time.perf_counter_ns()

print(f"Part 1: {part01}")
print(f"Part 2: {part02}")

print(f"Time: {(t2 - t1) / 1_000_000:.3f}ms")
