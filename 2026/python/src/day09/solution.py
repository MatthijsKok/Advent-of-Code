import time
from collections.abc import MutableMapping
from pathlib import Path
from typing import Literal, TypeIs, assert_never

type Tile = Literal["#", ".", "|", "-", "F", "7", "L", "J"]
type Direction = Literal["up", "down", "left", "right"]
type Coordinate = tuple[int, int]
type Board = MutableMapping[Coordinate, Tile]


def _is_tile(value: str) -> TypeIs[Tile]:
    return value in ("#", ".", "|", "-", "F", "7", "L", "J")


def _can_connect_to(board: Board, coord: Coordinate, direction: Direction) -> bool:
    tile: Tile = board[coord]
    # debug
    if tile != ".":
        raise ValueError(
            "Why are you calling `_can_connect_to()` for a tile that is not a damaged trace ('.')"
        )

    x, y = coord
    neighbour_tile: Tile | None
    match direction:
        case "up":
            neighbour_tile = board.get((x - 1, y))
        case "down":
            neighbour_tile = board.get((x + 1, y))
        case "left":
            neighbour_tile = board.get((x, y - 1))
        case "right":
            neighbour_tile = board.get((x, y + 1))
        case _:
            assert_never(direction)
    if neighbour_tile is None:
        # edge tiles
        return False
    match neighbour_tile:
        case "#":
            return False
        # case ".":
        #     # TODO !!! idk yet
        #     raise NotImplementedError
        case "|" if direction == "left" or direction == "right":
            return False
        case "-" if direction == "up" or direction == "down":
            return False
        # perhaps put "if"s inside case blocks?
        case "F" if direction == "down" or direction == "right":
            return False
        case "7" if direction == "down" or direction == "left":
            return False
        case "L" if direction == "up" or direction == "right":
            return False
        case "J" if direction == "up" or direction == "left":
            return False
        case _:
            return True


def deduce_traces(board: Board) -> Board:
    # _can_connect_to((0, 0), "left")

    # idea
    # 1. put all coords in "alive" set
    # 2. while loop through set
    # 3. handle coord
    #       - remove tile from "alive" set
    #       - check neighbours
    #       - find if the tile can become something
    #       - if transform tile, mark all neighbours as alive
    #

    alive_coords: set[Coordinate] = {c for c, t in board.items() if t == "."}
    while alive_coords:
        print("=" * 80)
        print("deduce_traces...")
        print(f"{sorted(alive_coords)=}")
        print("BOARD")
        print(_serialize_board(board))
        print()
        # print()
        # print()
        # print()

        candidate = alive_coords.pop()
        c_x, c_y = candidate
        neighbour_coords: list[Coordinate] = [
            (c_x - 1, c_y),
            (c_x + 1, c_y),
            (c_x, c_y - 1),
            (c_x, c_y + 1),
        ]

        cc_up = _can_connect_to(board, candidate, "up")
        cc_down = _can_connect_to(board, candidate, "down")
        cc_left = _can_connect_to(board, candidate, "left")
        cc_right = _can_connect_to(board, candidate, "right")

        # if sum(1 for n in [cc_up, cc_down, cc_left, cc_right] if n) != 2:
        #     continue
        cc_neighbours = [cc_up, cc_down, cc_left, cc_right]
        cc_n_count = sum(1 for n in cc_neighbours if n)
        if cc_n_count > 2:
            continue
        # TODOOOOO
        # hmmmm maybe we _do_ have to do something with cc_n_count == 1 ?

        # TODO don't wake up ALL 4 neighbours, but depending on open directions
        for neighbour_coord in neighbour_coords:
            neighbour_tile: Tile | None = board.get(neighbour_coord)
            # if neighbour_tile is not None and neighbour_tile == ".":
            #     alive_coords.add(neighbour_coord)
            if neighbour_tile == ".":
                alive_coords.add(neighbour_coord)
        # alive_coords.add((c_x - 1, c_y))
        # alive_coords.add((c_x + 1, c_y))
        # alive_coords.add((c_x, c_y - 1))
        # alive_coords.add((c_x, c_y + 1))

        if cc_up and cc_down:
            if cc_left or cc_right:
                # debug
                raise ValueError("sum ting wong")
            board[candidate] = "|"
            # perhaps extract to singular if blocks above this?
            # alive_coords.add((c_x - 1, c_y))
            # alive_coords.add((c_x + 1, c_y))
        elif cc_left and cc_right:
            if cc_up or cc_down:
                # debug
                raise ValueError("sum ting wong")
            board[candidate] = "-"
            # alive_coords.add((c_x, c_y - 1))
            # alive_coords.add((c_x, c_y + 1))
        elif cc_down and cc_right:
            board[candidate] = "F"
            # alive_coords.add((c_x + 1, c_y))
            # alive_coords.add((c_x, c_y + 1))
        elif cc_down and cc_left:
            board[candidate] = "7"
        elif cc_up and cc_right:
            board[candidate] = "L"
        elif cc_up and cc_left:
            board[candidate] = "J"
        else:
            print(f"{candidate=} | {cc_up=} | {cc_down=} | {cc_left=} | {cc_right=}")
            raise ValueError(" idk man ")

    return board


def board_print_time(board: Board) -> int:
    raise NotImplementedError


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
    # print(board_items)
    for coord, tile in board_items:
        x, y = coord
        if y == 0 and x != 0:
            result += "\n"
        result += tile
    return result


def solve_part1(puzzle_input: str) -> int:
    return 0


def solve_part2(puzzle_input: str) -> int:
    return 0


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
