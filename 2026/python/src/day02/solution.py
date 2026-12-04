import time
from pathlib import Path

input_file = Path(__file__).parent / "input.txt"
input_str = input_file.read_text()

t1 = time.perf_counter_ns()

PATTERN = "roygbv"
PATTERN_LEN = len(PATTERN)  # 6


def solve_part1(program: str) -> int:
    program_indexes = [PATTERN.index(c) for c in program]
    pos = 0
    prev = 0
    for idx in program_indexes:
        if idx <= prev:
            pos += 1
        prev = idx
    return pos * PATTERN_LEN + prev


def solve_part2(program: str) -> int:
    sort_order = PATTERN[0] + PATTERN[:0:-1]  # rvbgyo
    unique_colors = set(program)
    color_offsets = [sort_order.index(c) for c in unique_colors]
    return len(program) * PATTERN_LEN - max(color_offsets, default=0)


part01 = solve_part1(input_str)
part02 = solve_part2(input_str)

t2 = time.perf_counter_ns()

print(f"Part 1: {part01}")
print(f"Part 2: {part02}")

print(f"Time: {(t2 - t1) / 1_000_000:.3f}ms")
