from pathlib import Path

import pytest

from day03 import solve_part1, solve_part2


@pytest.fixture(scope="module")
def day03_input() -> str:
    return Path(__file__).parent.joinpath("day03_input.txt").read_text()


def test_part1_solution(day03_input: str):
    assert solve_part1(day03_input) == 371


@pytest.mark.parametrize(
    ("map", "count"),
    [
        (
            """
            #...#
            .....
            .....
            .....
            #...#""",
            1,
        ),
        (
            """
            .#..#
            .....
            .....
            .#..#
            .....""",
            1,
        ),
        (
            """
            .....
            .....
            .##..
            .##..
            .....""",
            1,
        ),
        (
            """
            #.###
            .##.#
            ##.##
            .#.#.
            .##.#""",
            1,
        ),
        (
            """
            #..#
            .##.
            .##.
            #..#""",
            2,
        ),
        (
            """
            #...#
            .....
            ..#.#
            .....
            #.#.#""",
            2,
        ),
        (
            """
            #...#..
            .......
            ..#...#
            .......
            #...#..
            .......
            ..#...#""",
            2,
        ),
        (
            """
            .##..
            .##.#
            .....
            #.##.
            ..##.""",
            2,
        ),
        (
            """
            #.#.#
            .....
            #.#.#
            .....
            #.#.#""",
            5,
        ),
        (
            """
            #####
            #####
            #####
            #####
            #####""",
            30,
        ),
    ],
)
def test_part1_examples(map, count):
    assert solve_part1(map) == count


def test_part2_solution(day03_input: str):
    assert solve_part2(day03_input) == 1907


@pytest.mark.parametrize(
    "map",
    [
        """
        #...#
        .....
        .....
        .....
        #...#""",
        """
        .#...
        ....#
        .....
        #....
        ...#.""",
        """
        ..#..
        .....
        #...#
        .....
        ..#..""",
        """
        ....#..
        .......
        #......
        .......
        ......#
        .......
        ..#....""",
    ],
)
def test_part2_examples_with_one(map):
    assert solve_part2(map) == 1


@pytest.mark.parametrize(
    "map",
    [
        """
        #..#..#
        .......
        .......
        #..#..#
        .......
        .......
        #..#..#""",
        """
        ..#....
        ....#..
        .#....#
        ...#...
        #....#.
        ..#....
        ....#..""",
    ],
)
def test_part2_examples_with_six(map):
    assert solve_part2(map) == 6


def test_part2_examples_5():
    map = """
    #.###
    .##.#
    ##.##
    .#.#.
    .##.#"""
    assert solve_part2(map) == 5


def test_part2_examples_196():
    map = """
    #######
    #######
    #######
    #######
    #######
    #######
    #######"""
    assert solve_part2(map) == 196
