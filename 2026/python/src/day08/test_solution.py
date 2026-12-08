from pathlib import Path

import pytest

from .solution import solve_part1, solve_part2


@pytest.fixture(scope="module")
def input_text() -> str:
    return Path(__file__).parent.joinpath("input.txt").read_text()


### PART 1 ###


def test_part1_solution(input_text: str):
    assert solve_part1(input_text) == "vgqwghpqwmbhpqvq"


def test_part1_example():
    example = """Seed: abcde
    Password start: 60
    Password length: 8"""
    assert solve_part1(example) == "dceacbed"


### PART 2 ###


def test_part2_solution(input_text: str):
    assert solve_part2(input_text) == "mbqpqvgmbhpwqvgm"


def test_part2_example():
    example = """Seed: abcde
    Password start: 60
    Password length: 8"""
    assert solve_part2(example) == "edebcaac"
