import time
from collections.abc import Callable
from functools import partial
from itertools import product
from pathlib import Path


def _press_normal(screen: str, pressed: int) -> str:
    if screen == "0":
        return str(pressed)
    return screen + str(pressed)


def _press_mult(screen: str, pressed: int) -> str:
    return str(int(screen) * pressed)


def _press_div(screen: str, pressed: int) -> str:
    return str(int(screen) // pressed)


def _press_replace(screen: str, pressed: tuple[str, str]) -> str:
    return screen.replace(pressed[0], pressed[1])


def _press_oct(screen: str) -> str:
    return oct(int(screen)).removeprefix("0o")


def _press_bksp(screen: str) -> str:
    if len(screen) == 1:
        return str(0)
    return screen[:-1]


def _parse_button(button: str) -> Callable[[str], str]:
    button = button.removeprefix("[").removesuffix("]")
    match button:
        case "oct":
            return _press_oct
        case "bksp":
            return _press_bksp
        case _ if button.startswith("*"):
            return partial(_press_mult, pressed=int(button[1:]))
        case _ if button.startswith("/"):
            return partial(_press_div, pressed=int(button[1:]))
        case _ if "->" in button:
            old, new = button.split("->", maxsplit=1)
            return partial(_press_replace, pressed=(old, new))
        case _ if button.isdecimal():
            return partial(_press_normal, pressed=int(button))
        case _:
            raise ValueError(f"unknown button: {button}")


def solve_part1(program: str) -> int:
    parsed_buttons = [_parse_button(b) for b in program.split()]
    # print(parsed_buttons)
    reachable_numbers: set[int] = set()
    for button_combination in product(parsed_buttons, repeat=3):
        screen = "0"
        for button_press in button_combination:
            screen = button_press(screen)
        reachable_numbers.add(int(screen))
    return sum(reachable_numbers)


def solve_part2(program: str) -> int:
    max_digits = 4
    parsed_buttons = [_parse_button(b) for b in program.split()]
    reached_screens = {"0"}
    new_screens = {"0"}
    while len(new_screens) > 0:
        screens_next: set[str] = set()
        for screen in new_screens:
            for button_press in parsed_buttons:
                result_screen = button_press(screen)
                if (
                    len(result_screen) <= max_digits
                    and result_screen not in reached_screens
                ):
                    reached_screens.add(result_screen)
                    screens_next.add(result_screen)
        new_screens = screens_next
    return sum({int(s) for s in reached_screens})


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
