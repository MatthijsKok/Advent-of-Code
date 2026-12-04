import time
from pathlib import Path

input_file = Path(__file__).parent / "input.txt"
input_str = input_file.read_text()

t1 = time.perf_counter_ns()


def _does_barcode_fit_pattern_length(barcode: str, pattern_length: int) -> bool:
    # if cost == len(barcode):
    #     return True
    pattern = list(barcode[:pattern_length])
    for i, color in enumerate(barcode):
        if color == "?":
            continue
        slot = i % pattern_length
        if pattern[slot] == "?":
            pattern[slot] = color
        elif pattern[slot] != color:
            return False
    return True


def _find_barcode_cost(barcode: str) -> int:
    cost = 1
    while not _does_barcode_fit_pattern_length(barcode, cost):
        cost += 1
    return cost


def solve_part1(barcodes_text: str) -> int:
    total = 0
    for barcode in barcodes_text.split():
        total += _find_barcode_cost(barcode)
    return total


def solve_part2(program: str) -> int:
    return 0


part01 = solve_part1(input_str)
part02 = solve_part2(input_str)

t2 = time.perf_counter_ns()

print(f"Part 1: {part01}")
print(f"Part 2: {part02}")

print(f"Time: {(t2 - t1) / 1_000_000:.3f}ms")
