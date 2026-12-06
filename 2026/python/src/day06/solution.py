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


def solve_part2(program: str) -> str:
    neighbours_lookup = _parse_input(program)
    known_coords = [
        (1, (47, 30)),
        (2, (29, 59)),
        (3, (56, 35)),
    ]
    target_id = 2026
    # 1. calc distance to known points
    # 2. solve target coords
    # ORRR
    # 1. walk FROM target_id, remember distance.
    # 2. when you see a known_coord, store the distance
    # 3. solve when you have all distances to known coords

    visited: set[int] = {target_id}
    queue = deque([target_id])

    node_distances: dict[int, int] = {2026: 0}
    wanted_light_ids = {id for id, coords in known_coords}

    # while queue:
    while queue and wanted_light_ids:
        # if len(queue) < 10:  # very useful debug to see that last steps are correct!
        #     print(queue)
        node = queue.popleft()
        current_distance = node_distances[node]
        for n in neighbours_lookup[node]:
            if n not in visited:
                visited.add(n)
                queue.append(n)
                wanted_light_ids.discard(n)
                if node_distances.get(n, None) is not None:
                    raise ValueError("some ting wong")
                node_distances[n] = current_distance + 1
                # => Only need to do this for known coords
                # if n in known_light_ids:
                #     node_distances[n] = current_distance + 1
                # WRONG! otherwise don't known distance halfway
    # print(node_distances)
    for id, coord in known_coords:
        print(f"target: {target_id} is {node_distances[id]} from id {id} at {coord}")
    # print(node_distances[1])
    # print(node_distances[2])
    # print(node_distances[3])

    # TODO: work out by hand
    # (x - x1)^2 + (y - y1)^2 = r1^2
    # (x - x2)^2 + (y - y2)^2 = r2^2
    # (x - x3)^2 + (y - y3)^2 = r3^2
    x1, y1 = known_coords[0][1]
    r1 = node_distances[known_coords[0][0]]
    x2, y2 = known_coords[1][1]
    r2 = node_distances[known_coords[1][0]]
    x3, y3 = known_coords[2][1]
    r3 = node_distances[known_coords[2][0]]

    # A = 2(x_1 - x_2)
    # B = 2(y_1 - y_2)
    # C = r_2^2 - r_1^2 - x_2^2 + x_1^2 - y_2^2 + y_1^2
    # D = 2(x_2 - x_3)
    # E = 2(y_2 - y_3)
    # F = r_3^2 - r_2^2 - x_3^2 + x_2^2 - y_3^2 + y_2^2

    #     c_A = 2 * (x2 - x1)
    #     c_B = 2 * (y2 - y1)
    #     c_C = r1**2 - r2**2 - x1**2 + x2**2 - y1**2 + y2**2
    #     c_D = 2 * (x3 - x2)
    #     c_E = 2 * (y3 - y2)
    #     c_F = r2**2 - r3**2 - x2**2 + x3**2 - y2**2 + y3**2
    #
    #     x = (c_C * c_E - c_F * c_B) / (c_A * c_E - c_B * c_D)
    #     y = (c_A * c_F - c_C * c_D) / (c_A * c_E - c_B * c_D)

    x = (
        (r1**2 - r2**2 - x1**2 + x2**2 - y1**2 + y2**2) * (2 * (y3 - y2))
        - (r2**2 - r3**2 - x2**2 + x3**2 - y2**2 + y3**2) * (2 * (y2 - y1))
    ) / ((2 * (x2 - x1)) * (2 * (y3 - y2)) - (2 * (y2 - y1)) * (2 * (x3 - x2)))
    y = (
        (2 * (x2 - x1)) * (r2**2 - r3**2 - x2**2 + x3**2 - y2**2 + y3**2)
        - (r1**2 - r2**2 - x1**2 + x2**2 - y1**2 + y2**2) * (2 * (x3 - x2))
    ) / ((2 * (x2 - x1)) * (2 * (y3 - y2)) - (2 * (y2 - y1)) * (2 * (x3 - x2)))

    final_coord = f"{x},{y}"

    # fuck.. this is not euclidian..... it is a grid with 1 distances....
    # FUCCKKK

    # wrong!
    return final_coord


part01 = solve_part1(input_str)
part02 = solve_part2(input_str)

t2 = time.perf_counter_ns()

print(f"Part 1: {part01}")
print(f"Part 2: {part02}")

print(f"Time: {(t2 - t1) / 1_000_000:.3f}ms")
