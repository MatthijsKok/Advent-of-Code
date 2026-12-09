import time
from collections.abc import MutableMapping
from pathlib import Path
from typing import Literal, TypeIs

type Tile = Literal["#", ".", "|", "-", "F", "7", "L", "J"]
type Direction = Literal["up", "down", "left", "right"]
type Coordinate = tuple[int, int]
type Board = MutableMapping[Coordinate, Tile]


def _is_tile(value: str) -> TypeIs[Tile]:
    return value in ("#", ".", "|", "-", "F", "7", "L", "J")


DX_UP = (-1, 0)
DX_DOWN = (1, 0)
DX_LEFT = (0, -1)
DX_RIGHT = (0, 1)
DX_DIRECTIONS: list[Coordinate] = [DX_UP, DX_DOWN, DX_LEFT, DX_RIGHT]

TILE_OPENINGS: dict[Tile, list[Coordinate]] = {
    "#": [],
    ".": [DX_UP, DX_DOWN, DX_LEFT, DX_RIGHT],
    "|": [DX_UP, DX_DOWN],
    "-": [DX_LEFT, DX_RIGHT],
    "F": [DX_DOWN, DX_RIGHT],
    "7": [DX_DOWN, DX_LEFT],
    "L": [DX_UP, DX_RIGHT],
    "J": [DX_UP, DX_LEFT],
}


def trace_loop_to_end(
    board: Board, previous: Coordinate, current: Coordinate
) -> Coordinate:
    while board[current] != ".":
        x, y = current
        for dx, dy in TILE_OPENINGS[board[current]]:
            neighbour = (x + dx, y + dy)
            if neighbour != previous:
                previous, current = current, neighbour
                break
    return current


def deduce_traces(board: Board, *, single_loop: bool = False) -> Board:

    alive_coords: set[Coordinate] = {
        coord for coord, tile in board.items() if tile == "."
    }
    while alive_coords:
        candidate = alive_coords.pop()
        x, y = candidate
        possible_tiles: set[Tile] = set(TILE_OPENINGS) - {"#", "."}
        damaged_neighbour_coords = []
        open_neighbour: Coordinate | None = None

        for dx_direction in DX_DIRECTIONS:
            dx, dy = dx_direction
            neighbour_coord = (x + dx, y + dy)
            # edge of the board acts like a wall
            neighbour_tile: Tile = board.get(neighbour_coord, "#")

            if neighbour_tile == ".":
                damaged_neighbour_coords.append(neighbour_coord)
                continue

            # need the neighbour to have this opening
            opposite_direction = (-dx, -dy)
            neighbour_openings = TILE_OPENINGS[neighbour_tile]
            is_neighbour_open_to_us = opposite_direction in neighbour_openings
            if is_neighbour_open_to_us:
                open_neighbour = neighbour_coord

            possible_tiles_new: set[Tile] = set()
            for tile in possible_tiles:
                are_we_open_to_neighbour = dx_direction in TILE_OPENINGS[tile]
                if are_we_open_to_neighbour == is_neighbour_open_to_us:
                    # for "both open" AND for "both closed"
                    possible_tiles_new.add(tile)
            possible_tiles = possible_tiles_new

        if single_loop and open_neighbour is not None and len(possible_tiles) > 1:
            loop_end_coord = trace_loop_to_end(board, candidate, open_neighbour)
            end_x, end_y = loop_end_coord
            dx_direction_to_loop_end = (end_x - x, end_y - y)
            possible_tiles_new: set[Tile] = set()
            for tile in possible_tiles:
                are_we_open_to_loop_end = (
                    dx_direction_to_loop_end in TILE_OPENINGS[tile]
                )
                if not are_we_open_to_loop_end:
                    possible_tiles_new.add(tile)
            possible_tiles = possible_tiles_new

        if len(possible_tiles) != 1:
            # we can't know this tile yet
            continue
        board[candidate] = possible_tiles.pop()
        alive_coords.update(damaged_neighbour_coords)
    return board


def board_print_time(board: Board) -> int:
    print_time: dict[Tile, int] = {
        "#": 0,
        ".": 0,
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
    }
    return sum(print_time[tile] * (1 + x + y * 1000) for (x, y), tile in board.items())


def _parse_board(puzzle_input: str) -> Board:
    board: Board = {}
    for x, row in enumerate(puzzle_input.split()):
        for y, tile in enumerate(row):
            if not _is_tile(tile):
                raise TypeError(f"{tile=!r} at {(x, y)} is not a Tile")
            board[(x, y)] = tile
    return board


def _serialize_board(board: Board) -> str:
    result = ""
    board_items = sorted(board.items())
    for coord, tile in board_items:
        x, y = coord
        if y == 0 and x != 0:
            result += "\n"
        result += tile
    return result


def solve_part1(puzzle_input: str) -> int:
    board = _parse_board(puzzle_input)
    board = deduce_traces(board)
    return board_print_time(board)


def solve_part2(puzzle_input: str) -> int:
    board = _parse_board(puzzle_input)
    while "." in board.values():
        board = deduce_traces(board, single_loop=True)
    return board_print_time(board)


def main() -> None:
    input_file = Path(__file__).parent / "input.txt"
    input_str = input_file.read_text()

    t1 = time.perf_counter_ns()

    part01 = solve_part1(input_str)
    part02 = solve_part2(input_str)

    t2 = time.perf_counter_ns()

    print(f"Part 1: {part01}")
    print(f"Part 2: {part02}")

    print(f"Time: {(t2 - t1) / 1_000_000:.3f}ms")


if __name__ == "__main__":
    main()
