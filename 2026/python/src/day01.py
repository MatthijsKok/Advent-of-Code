import time
from pathlib import Path

input_file = Path(__file__).parent / "day01_input.txt"
input = input_file.read_text()

t1 = time.perf_counter_ns()

part01 = 0
print(f"Part 1: {part01}")

part02 = 0
print(f"Part 2: {part02}")

t2 = time.perf_counter_ns()
print(f"Time: {(t2 - t1) / 1_000_000:.3f}ms")
