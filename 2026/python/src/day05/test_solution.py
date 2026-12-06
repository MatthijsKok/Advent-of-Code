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
    ],
)
def test_part1_examples(example, answer):
    assert solve_part1(example) == answer


def test_part1_includes_shorter_sequences():
    assert solve_part1("[1]") == 1 + 11 + 111


### PART 2 ###


def test_part2_solution(input_text: str):
    assert solve_part2(input_text) == 41730060


@pytest.mark.parametrize(
    ("example", "answer"),
    [
        ("[9] [*9] [/2] [1->9] [oct] [bksp]", 35332647),
    ],
)
def test_part2_examples(example, answer):
    assert solve_part2(example) == answer


def test_part2_ignore_more_than_four_digits():
    assert solve_part2("[1]") == 1 + 11 + 111 + 1111


def test_part2_ignore_leading_zeros_in_sum():
    assert solve_part2("[1] [1->0]") == 1 + 11 + 111 + 1111
