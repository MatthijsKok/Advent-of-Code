import time
from pathlib import Path

input_file = Path(__file__).parent / "input.txt"
input_str = input_file.read_text()

t1 = time.perf_counter_ns()


def solve_part1(program: str) -> int:
    return 0


def solve_part2(program: str) -> int:
    return 0


def main() -> None:
    input_file = Path(__file__).parent / "input.txt"
    input_str = input_file.read_text()

    t1 = time.perf_counter_ns()

    part01 = solve_part1(input_str)
    part02 = solve_part2(input_str)

    t2 = time.perf_counter_ns()

    print(f"Part 1: {part01}")
    print(f"Part 2: {part02}")

    print(f"Time: {(t2 - t1) / 1_000_000:.3f}ms")


if __name__ == "__main__":
    main()
