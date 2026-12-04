import time
from pathlib import Path

input_file = Path(__file__).parent / "day02_input.txt"
input_str = input_file.read_text()

t1 = time.perf_counter_ns()

PATTERN = "roygbv"
PATTERN_LEN = len(PATTERN)  # 6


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


def solve_part2(program: str) -> int:
    program = part2_sort_program(program)
    return solve_part1(program)


def part2_sort_program(program: str) -> str:
    pattern_rev = PATTERN[::-1]  # vbgyor
    sort_order = pattern_rev[-1:] + pattern_rev[:-1]  # rvbgyo

    # Python docs "Decorate-Sort-Undecorate"
    # https://docs.python.org/3/howto/sorting.html#decorate-sort-undecorate
    decorated = [(sort_order.index(c), c) for c in program]
    decorated.sort()
    return "".join([c for (_, c) in decorated])


part01 = solve_part1(input_str)
part02 = solve_part2(input_str)

t2 = time.perf_counter_ns()

print(f"Part 1: {part01}")
print(f"Part 2: {part02}")

print(f"Time: {(t2 - t1) / 1_000_000:.3f}ms")
