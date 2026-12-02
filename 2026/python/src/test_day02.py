from pathlib import Path

import pytest

from day02 import solve_part1


@pytest.fixture
def day02_input() -> str:
    return Path(__file__).parent.joinpath("day02_input.txt").read_text()


def test_part1_solution(day02_input: str):
    assert solve_part1(day02_input) == 3701


@pytest.mark.parametrize(
    ("program", "distance"),
    [
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ],
)
def test_part1_examples(program, distance):
    assert solve_part1(program) == distance
