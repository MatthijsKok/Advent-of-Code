import time
from pathlib import Path

input_file = Path(__file__).parent / "input.txt"
input_str = input_file.read_text()

t1 = time.perf_counter_ns()

PATTERN = "roygbv"


def _does_pattern_match_input(pattern: str, input: str) -> bool:
    pattern_len = len(pattern)
    if len(input) < pattern_len:
        return False
    for i, c in enumerate(input):
        if c == "?":
            continue
        if c != pattern[i % pattern_len]:
            return False
    return True


def _find_barcode_cost(barcode: str) -> int:
    cost = 1
    while cost < len(barcode):
        pattern = barcode[:cost]
        if "?" in pattern:
            ...
        else:
            if _does_pattern_match_input(pattern, barcode):
                return cost
        cost += 1
    return cost

def solve_part1(barcodes_text: str) -> int:
    total = 0
    for barcode in barcodes_text.split():
        pattern_size = 1
        # TODO ? in pattern
        if _does_pattern_match_input(barcode[:pattern_size], barcode):
            total += pattern_size
            continue
    return total


def solve_part2(program: str) -> int:
    return 0


part01 = solve_part1(input_str)
part02 = solve_part2(input_str)

t2 = time.perf_counter_ns()

print(f"Part 1: {part01}")
print(f"Part 2: {part02}")

print(f"Time: {(t2 - t1) / 1_000_000:.3f}ms")
