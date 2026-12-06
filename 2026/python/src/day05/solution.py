import time
from collections.abc import Callable
from pathlib import Path


def _parse_button(button: str) -> Callable[[str], str]:
    button = button.removeprefix("[").removesuffix("]")
    match button:
        case "oct":
            return lambda screen: format(int(screen), "o")
        case "bksp":
            return lambda screen: screen[:-1] or "0"
        case _ if button.startswith("*"):
            factor = int(button[1:])
            return lambda screen: str(int(screen) * factor)
        case _ if button.startswith("/"):
            factor = int(button[1:])
            return lambda screen: str(int(screen) // factor)
        case _ if "->" in button:
            old, new = button.split("->", maxsplit=1)
            return lambda screen: screen.replace(old, new)
        case _:
            return lambda screen: button if screen == "0" else screen + button


def _reachable_screens_sum(
    buttons: list[Callable[[str], str]],
    *,
    max_presses: int | None = None,
    max_screen_size: int | None = None,
) -> int:
    pressed_count = 0
    reached_screens = {"0"}
    new_screens = ["0"]
    while len(new_screens) > 0 and (max_presses is None or pressed_count < max_presses):
        pressed_count += 1
        screens_next: list[str] = []
        for screen in new_screens:
            for button_press in buttons:
                result_screen = button_press(screen)
                if max_screen_size is not None and len(result_screen) > max_screen_size:
                    continue
                if result_screen in reached_screens:
                    continue
                reached_screens.add(result_screen)
                screens_next.append(result_screen)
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
