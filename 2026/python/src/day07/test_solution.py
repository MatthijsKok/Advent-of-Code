from pathlib import Path

import pytest

from .solution import solve_part1, solve_part2


@pytest.fixture(scope="module")
def input_text() -> str:
    return Path(__file__).parent.joinpath("input.txt").read_text()


### PART 1 ###


def test_part1_solution(input_text: str):
    assert solve_part1(input_text) == (17193, 13857)


def test_part1_example():
    example = """A is at 10606,13707
    B is +17,-161 from A
    C is -91,+60 from D
    E is at 10379,13888
    G is +0,-0 from H
    SHOVEL is between F and C
    F is at 9960,13817
    D is between E and B"""
    assert solve_part1(example) == (10185, 13797)


### PART 2 ###


@pytest.mark.skip
def test_part2_solution(input_text: str):
    assert solve_part2(input_text) == 0


@pytest.mark.skip
@pytest.mark.parametrize(
    ("example", "answer"),
    [
        ("abc", 0),
        ("xyz", 0),
    ],
)
def test_part2_examples(example, answer):
    assert solve_part2(example) == answer
