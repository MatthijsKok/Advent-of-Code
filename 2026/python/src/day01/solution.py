import math
import time
from collections import Counter
from pathlib import Path

input_file = Path(__file__).parent / "day01_input.txt"
input = input_file.read_text()

t1 = time.perf_counter_ns()

ids = [int(line) for line in input.split()]

bag = [id for (id, _) in Counter(ids).most_common()]

part01 = math.prod(bag[:3])
print(f"Part 1: {part01}")

part02 = math.prod(bag[-3:])
print(f"Part 2: {part02}")

t2 = time.perf_counter_ns()
print(f"Time: {(t2 - t1) / 1_000_000:.3f}ms")
