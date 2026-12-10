from pathlib import Path

import pytest

from .solution import calculate_path_costs, solve_part1, solve_part2


@pytest.fixture(scope="module")
def input_text() -> str:
    return Path(__file__).parent.joinpath("input.txt").read_text()


### PART 1 ###


def test_part1_solution(input_text: str):
    assert solve_part1(input_text) == 0


@pytest.mark.parametrize(
    ("example", "answer"),
    [
        (
            """
            ###################
            #@#...#@....#@....#
            #.#.#.#.###.#.#####
            #...#.#.#.#.#.#...#
            #.#####.#.#.#.#.#.#
            #....S#...#S#...#S#
            ###################
            """,
            28,
        ),
        (
            """
            #########################
            #@..#.#@....#@..#.#@....#
            #.###.#.#####.#.#.#####.#
            #.....#.#...#.#.#.#.#...#
            #####.#.#.###.###.#.#.###
            #....S#....S#....S#....S#
            #########################
            """,
            36,
        ),
        (
            """
            #########################
            #@..#...#@....#.#@......#
            #.#.#.#.#.#####.#.#.#####
            #.#...#.#.#.....#.#.....#
            #.#######.#.###.#.#####.#
            #...#...#.#...#.#.#...#.#
            #.#.#.###.###.#.#.###.#.#
            #.#....S#.....#S#...#..S#
            #########################
            """,
            48,
        ),
    ],
)
def test_part1_calculate_path_example(example, answer):
    assert calculate_path_costs(example) == answer


@pytest.mark.parametrize(
    ("example", "answer"),
    [
        ("abc", 0),
        ("xyz", 0),
    ],
)
def test_part1_examples(example, answer):
    assert solve_part1(example) == answer


### PART 2 ###


def test_part2_solution(input_text: str):
    assert solve_part2(input_text) == 0


@pytest.mark.parametrize(
    ("example", "answer"),
    [
        ("abc", 0),
        ("xyz", 0),
    ],
)
def test_part2_examples(example, answer):
    assert solve_part2(example) == answer
