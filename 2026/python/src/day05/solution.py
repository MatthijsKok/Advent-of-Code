import time
from collections.abc import Callable
from functools import partial
from pathlib import Path


def _press_normal(screen: str, pressed: str) -> str:
    if screen == "0":
        return pressed
    return screen + pressed


def _press_mult(screen: str, pressed: str) -> str:
    return str(int(screen) * int(pressed))


def _press_div(screen: str, pressed: str) -> str:
    return str(int(screen) // int(pressed))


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
            return partial(_press_mult, pressed=button[1:])
        case _ if button.startswith("/"):
            return partial(_press_div, pressed=button[1:])
        case _ if "->" in button:
            old, new = button.split("->", maxsplit=1)
            return partial(_press_replace, pressed=(old, new))
        case _ if button.isdecimal():
            return partial(_press_normal, pressed=button)
        case _:
            raise ValueError(f"unknown button: {button}")


def _reachable_screens_sum(
    buttons: list[Callable[[str], str]],
    *,
    max_presses: int | None = None,
    max_screen_size: int | None = None,
) -> int:
    pressed_count = 0
    reached_screens = {"0"}
    new_screens = {"0"}
    while len(new_screens) > 0 and (max_presses is None or pressed_count < max_presses):
        pressed_count += 1
        screens_next: set[str] = set()
        for screen in new_screens:
            for button_press in buttons:
                result_screen = button_press(screen)
                # if (
                #     max_screen_size is None or len(result_screen) <= max_screen_size
                # ) and result_screen not in reached_screens:
                #     reached_screens.add(result_screen)
                #     screens_next.add(result_screen)
                if result_screen in reached_screens:
                    continue
                if max_screen_size is not None and len(result_screen) > max_screen_size:
                    continue
                reached_screens.add(result_screen)
                screens_next.add(result_screen)
        new_screens = screens_next
    return sum({int(s) for s in reached_screens})


def solve_part1(program: str) -> int:
    parsed_buttons = [_parse_button(b) for b in program.split()]
    return _reachable_screens_sum(parsed_buttons, max_presses=3)


def solve_part2(program: str) -> int:
    parsed_buttons = [_parse_button(b) for b in program.split()]
    return _reachable_screens_sum(parsed_buttons, max_screen_size=4)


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
