import time
from typing import TypedDict

type Coordinate = tuple[int, int]
type Path = tuple[Coordinate, list[Coordinate]]


class Area(TypedDict, closed=True):
    robot_start: Coordinate
    shelter: Coordinate
    paths: list[Path]


type Region = list[Area]


def calculate_area_path_costs(area: Area) -> int:
    cost = 0
    return cost


def calculate_region_path_costs(region: Region) -> int:
    cost = 0
    for area in region:
        cost += calculate_area_path_costs(area)
    return cost


def _parse_region(region_text: str) -> Region:
    for region_row in region_text.split():
        print(repr(region_row))
    raise NotImplementedError


def _parse_input(puzzle_input: str) -> list[Region]:
    return [_parse_region(region_text) for region_text in puzzle_input.split("\n\n")]


def solve_part1(puzzle_input: str) -> int:
    areas = _parse_input(puzzle_input)
    print(repr(areas[0]))
    # observations:
    # - the input only has "1-wide paths", aka no "town square"
    # - robots are completely isolated from eachother by walls
    # - each path belongs to exactly 1 robot
    # - robot starts in top-left of it's area

    return 0


def solve_part2(puzzle_input: str) -> int:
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
