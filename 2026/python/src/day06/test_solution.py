from pathlib import Path

import pytest

from .solution import solve_part1, solve_part2


@pytest.fixture(scope="module")
def input_text() -> str:
    return Path(__file__).parent.joinpath("input.txt").read_text()


### PART 1 ###


def test_part1_solution(input_text: str):
    assert solve_part1(input_text) == 538


def test_part1_example():
    example = """
    7-8
    6-9,8
    1-4,6
    5-7,6,2
    9-2,4
    3-1
    8-3"""
    assert solve_part1(example) == 6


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
