import time
from pathlib import Path

input_file = Path(__file__).parent / "day02_input.txt"
input_str = input_file.read_text()

t1 = time.perf_counter_ns()

# code here

part01 = 0
part02 = 0

t2 = time.perf_counter_ns()

print(f"Part 1: {part01}")
print(f"Part 2: {part02}")

print(f"Time: {(t2 - t1) / 1_000_000:.3f}ms")
