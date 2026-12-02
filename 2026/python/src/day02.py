import time
from pathlib import Path

input_file = Path(__file__).parent / "day02_input.txt"
input_str = input_file.read_text()

t1 = time.perf_counter_ns()

PATTERN = "roygbv"
PATTERN_LEN = len(PATTERN)


def solve_part1(program: str) -> int:
    program_indexes = [PATTERN.index(c) for c in program]
    pos = 0
    prev = 0
    for idx in program_indexes:
        cycle_start = pos // PATTERN_LEN * PATTERN_LEN
        if prev >= idx:
            cycle_start += PATTERN_LEN
        pos = cycle_start + idx
        prev = idx
    return pos


part01 = solve_part1(input_str)
print(f"Part 1: {part01}")

part02 = 0
print(f"Part 2: {part02}")

t2 = time.perf_counter_ns()
print(f"Time: {(t2 - t1) / 1_000_000:.3f}ms")
