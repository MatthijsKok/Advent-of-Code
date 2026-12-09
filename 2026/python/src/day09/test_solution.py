from pathlib import Path

import pytest

from .solution import (
    Board,
    _parse_board,
    board_print_time,
    deduce_traces,
    solve_part1,
    solve_part2,
)


@pytest.fixture(scope="module")
def input_text() -> str:
    return Path(__file__).parent.joinpath("input.txt").read_text()


### PART 1 ###


def test_part1_solution(input_text: str):
    assert solve_part1(input_text) == 0


@pytest.fixture
def board_example() -> Board:
    board_text = """
    ...#..
    ......
    F...F.
    L..7..
    ......
    ...#..
    """
    return _parse_board(board_text)


@pytest.fixture
def board_example_deduced() -> Board:
    board_text = """
    F-7#F7
    L.....
    F..JF.
    L..7..
    F.....
    L-J#LJ
    """
    return _parse_board(board_text)


# @pytest.mark.skip
def test_part1_deduce_trace_example(board_example, board_example_deduced):
    assert deduce_traces(board_example) == board_example_deduced


@pytest.fixture
def board_tiny() -> Board:
    board_text = """
    ...
    .#.
    ...
    """
    return _parse_board(board_text)


@pytest.fixture
def board_tiny_deduced() -> Board:
    board_text = """
    F-7
    |#|
    L-J
    """
    return _parse_board(board_text)


def test_part1_deduce_trace_tiny(board_tiny, board_tiny_deduced):
    assert deduce_traces(board_tiny) == board_tiny_deduced


@pytest.fixture
def board_large() -> Board:
    board_text = """
    ..........
    .|.F..|...
    ..|....-..
    ...L.F-..J
    L...#...-.
    .....-...|
    ..7#L..|..
    |.........
    ..||..-.-.
    ..........
    """
    return _parse_board(board_text)


@pytest.fixture
def board_large_deduced() -> Board:
    board_text = """
    F7F-.....7
    |||F..|L..
    ..||FJL-..
    ...LJF-..J
    L..7#L..-7
    F..JF-.F7|
    |F7#L..|||
    |||F...JLJ
    ||||..---7
    LJLJL----J
    """
    return _parse_board(board_text)


@pytest.mark.skip
def test_part1_deduce_trace_large(board_large, board_large_deduced):
    assert deduce_traces(board_large) == board_large_deduced


@pytest.mark.skip
def test_part1_board_print_time_example(board_example_deduced):
    assert board_print_time(board_example_deduced) == 290521


@pytest.mark.skip
def test_part1_board_print_time_tiny(board_tiny_deduced):
    assert board_print_time(board_tiny_deduced) == 50104


@pytest.mark.skip
def test_part1_board_print_time_large(board_large_deduced):
    assert board_print_time(board_large_deduced) == 1853455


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
