import re
import time
from itertools import combinations, groupby
from pathlib import Path

TREE_CHAR = re.compile("#")


def _parse_input(input_text: str) -> list[tuple[int, int]]:
    return [
        (r, c)
        for r, row in enumerate(input_text.split())
        for c, cell in enumerate(row)
        if cell == "#"
    ]
    # grid_dimension_size = input_text.index("\n")
    # stride = grid_dimension_size + 1  # account for the newline character
    # tree_iter = TREE_CHAR.finditer(input_text)
    # return [divmod(tree_match.start(), stride) for tree_match in tree_iter]


def solve_part1(puzzle_input: str) -> int:
    trees_list = _parse_input(puzzle_input)
    # print(trees)
    trees_set = set(trees_list)

    count = 0
    for x1, row_trees in groupby(trees_list, key=lambda t: t[0]):
        row_trees_cols = (col for _row, col in row_trees)
        for y1, y2 in combinations(row_trees_cols, 2):
            x2 = x1 + (y2 - y1)
            tree3 = (x2, y1)
            tree4 = (x2, y2)
            if tree3 in trees_set and tree4 in trees_set:
                count += 1
    return count


def solve_part2(puzzle_input: str) -> int:
    trees_list = _parse_input(puzzle_input)
    # print(trees)
    trees_set = set(trees_list)

    count = 0
    for (x1, y1), (x2, y2) in combinations(trees_list, 2):
        dy = y2 - y1
        if dy <= 0:
            continue
        dx = x2 - x1
        tree3 = (x1 + dy, y1 - dx)
        tree4 = (x2 + dy, y2 - dx)
        if tree3 in trees_set and tree4 in trees_set:
            count += 1
    return count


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
