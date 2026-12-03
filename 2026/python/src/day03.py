import time
from pathlib import Path

input_file = Path(__file__).parent / "day03_input.txt"
input_str = input_file.read_text()

t1 = time.perf_counter_ns()


def solve_part1(map: str) -> int:
    count = 0
    map_rows: list[str] = map.split()
    map_dim_size = len(map_rows[0])
    print(f"{map_dim_size=}")
    for row_idx, row in enumerate(map_rows):
        print(f"{row_idx=} | {row=}")
        for point_idx, point in enumerate(row):
            if point != "#":
                continue
            print(f"{point_idx=} | {point=}")
            loop_size = min(map_dim_size - row_idx, map_dim_size - point_idx)
            print(f"{loop_size=}")
            for i in range(loop_size):
                print(f"{i=}")
                if i == 0:
                    continue
                if row[point_idx + i] != "#":
                    continue
                if map_rows[row_idx + i][point_idx] != "#":
                    continue
                if map_rows[row_idx + i][point_idx + i] != "#":
                    continue
                count += 1
    return count


def solve_part2(map: str) -> int:
    return 0


# part01 = solve_part1(input_str)
# part02 = solve_part2(input_str)

t2 = time.perf_counter_ns()

# print(f"Part 1: {part01}")
# print(f"Part 2: {part02}")

print(f"Time: {(t2 - t1) / 1_000_000:.3f}ms")
