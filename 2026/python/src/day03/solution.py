import time
from pathlib import Path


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
    r: list[str] = map.split()
    n = len(r)
    return sum(
        1 for x in range(n) for y in range(n) for i in range(1, n - max(x, y)) for j in range(i)
        if "#" == r[x + i][y + i - j] == r[x][y + j] == r[x + j][y + i] == r[x + i - j][y]
    )  # soup funny haha  # fmt: skip


def main() -> None:
    input_file = Path(__file__).parent / "input.txt"
    input_str = input_file.read_text()

    t1 = time.perf_counter_ns()

    part01: int = solve_part1(input_str)
    part02 = solve_part2(input_str)

    t2 = time.perf_counter_ns()

    print(f"Part 1: {part01}")
    print(f"Part 2: {part02}")

    print(f"Time: {(t2 - t1) / 1_000_000:.3f}ms")


if __name__ == "__main__":
    main()
