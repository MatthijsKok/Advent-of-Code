import time
from pathlib import Path

input_file = Path(__file__).parent / "day03_input.txt"
input_str = input_file.read_text()

t1 = time.perf_counter_ns()


def solve_part1(map: str) -> int:
    count = 0
    map_rows: list[str] = map.split()
    map_dim_size = len(map_rows[0])
    for row_idx in range(map_dim_size):
        for point_idx in range(map_dim_size):
            if map_rows[row_idx][point_idx] != "#":
                continue
            for i in range(1, map_dim_size - max(row_idx, point_idx)):
                if map_rows[row_idx][point_idx + i] != "#":
                    continue
                if map_rows[row_idx + i][point_idx] != "#":
                    continue
                if map_rows[row_idx + i][point_idx + i] != "#":
                    continue
                count += 1
    return count


def solve_part2(map: str) -> int:
    count = 0
    map_rows: list[str] = map.split()
    map_dim_size = len(map_rows[0])
    for row_idx in range(map_dim_size):
        for point_idx in range(map_dim_size):
            for size in range(1, map_dim_size - max(row_idx, point_idx)):
                for rot in range(size):
                    if (
                        map_rows[row_idx][point_idx + rot] == "#"
                        and map_rows[row_idx + rot][point_idx + size] == "#"
                        and map_rows[row_idx + size - rot][point_idx] == "#"
                        and map_rows[row_idx + size][point_idx + size - rot] == "#"
                    ):
                        count += 1
    return count


part01 = solve_part1(input_str)
part02 = solve_part2(input_str)

t2 = time.perf_counter_ns()

print(f"Part 1: {part01}")
print(f"Part 2: {part02}")

print(f"Time: {(t2 - t1) / 1_000_000:.3f}ms")
