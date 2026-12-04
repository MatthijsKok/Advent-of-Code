from pathlib import Path

import pytest

from .solution import solve_part1, solve_part2


@pytest.fixture(scope="module")
def input_text() -> str:
    return Path(__file__).parent.joinpath("input.txt").read_text()


### PART 1 ###


def test_part1_solution(input_text: str):
    assert solve_part1(input_text) == 7960


@pytest.mark.parametrize(
    ("example", "answer"),
    [
        ("rgbrgbrgbr", 3),
        ("?rv", 2),
        ("o??v???y", 5),
        ("??bg?v??", 4),
        ("??b?????", 1),
        ("???", 1),
    ],
)
def test_part1_examples(example, answer):
    assert solve_part1(example) == answer


### PART 2 ###


def test_part2_solution(input_text: str):
    assert solve_part2(input_text) == 0


@pytest.mark.skip
@pytest.mark.parametrize(
    ("example", "answer"),
    [
        ("rybryb", 32),
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103),
    ],
)
def test_part2_examples(example, answer):
    assert solve_part2(example) == answer
