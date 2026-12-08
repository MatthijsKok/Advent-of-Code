import time
from pathlib import Path


def _parse_input(input_text: str) -> tuple[str, int, int]:
    lines = input_text.splitlines()
    seed = lines[0].split(": ", maxsplit=1)[1]
    start = int(lines[1].split(": ", maxsplit=1)[1])
    length = int(lines[2].split(": ", maxsplit=1)[1])
    return seed, start, length


def solve_part1(program: str) -> str:
    seed, start, length = _parse_input(program)
    start_idx = start - 1
    stop_idx = start_idx + length

    cur = 0
    phrase = seed
    while len(phrase) < stop_idx:
        new_chunk = phrase[cur : 2 * cur + 1]
        phrase += new_chunk[::-1]
        cur += 1
    return phrase[start_idx:stop_idx]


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
