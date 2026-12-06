from pathlib import Path

import pytest

from .solution import solve_part1, solve_part2


@pytest.fixture(scope="module")
def input_text() -> str:
    return Path(__file__).parent.joinpath("input.txt").read_text()


### PART 1 ###


def test_part1_solution(input_text: str):
    assert solve_part1(input_text) == 16122


@pytest.mark.parametrize(
    ("example", "answer"),
    [
        ("[9] [*9] [/2] [1->9] [oct] [bksp]", 4268),
        # ("xyz", 0),
    ],
)
def test_part1_examples(example, answer):
    assert solve_part1(example) == answer


### PART 2 ###


def test_part2_solution(input_text: str):
    assert solve_part2(input_text) == 41730060


@pytest.mark.parametrize(
    ("example", "answer"),
    [
        ("[9] [*9] [/2] [1->9] [oct] [bksp]", 35332647),
        # ("xyz", 0),
    ],
)
def test_part2_examples(example, answer):
    assert solve_part2(example) == answer
