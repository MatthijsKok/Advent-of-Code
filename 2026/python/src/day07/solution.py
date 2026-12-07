import time
from collections import defaultdict
from collections.abc import Mapping
from dataclasses import dataclass, field
from enum import StrEnum
from pathlib import Path
from typing import ClassVar


class FactKind(StrEnum):
    Location = "location"
    Relative = "relative"
    Between = "between"


@dataclass
class Fact:
    kind: ClassVar[FactKind] = field(init=False, repr=False)
    id: str


@dataclass
class LocationFact(Fact):
    kind: ClassVar[FactKind] = field(default=FactKind.Location, init=False, repr=False)
    coords: tuple[int, int]


@dataclass
class RelativeFact(Fact):
    kind: ClassVar[FactKind] = field(default=FactKind.Relative, init=False, repr=False)
    coords_translation: tuple[int, int]
    other_id: str


@dataclass
class BetweenFact(Fact):
    kind: ClassVar[FactKind] = field(default=FactKind.Between, init=False, repr=False)
    other_ids: tuple[str, str]


def _parse_location_fact(line: str) -> LocationFact:
    if " is at " not in line:
        raise ValueError(f"not a LocationFact: {line}")
    id, coords_text = line.split(" is at ", maxsplit=1)
    x, y = coords_text.split(",", maxsplit=1)
    return LocationFact(id=id, coords=(int(x), int(y)))


def _parse_relative_fact(line: str) -> RelativeFact:
    if " from " not in line:
        raise ValueError(f"not a RelativeFact: {line}")
    id, rest = line.split(" is ", maxsplit=1)
    rel_coords_text, other_id = rest.split(" from ", maxsplit=1)
    x, y = rel_coords_text.split(",", maxsplit=1)
    return RelativeFact(id=id, coords_translation=(int(x), int(y)), other_id=other_id)


def _parse_between_fact(line: str) -> BetweenFact:
    if " is between " not in line:
        raise ValueError(f"not a BetweenFact: {line}")
    id, rest = line.split(" is between ", maxsplit=1)
    other_id1, other_id2 = rest.split(" and ", maxsplit=1)
    return BetweenFact(id=id, other_ids=(other_id1, other_id2))


def _parse_input(input_text: str) -> list[Fact]:
    facts = []
    for line in input_text.splitlines():
        line = line.strip()
        if " is between " in line:
            facts.append(_parse_between_fact(line))
        elif " from " in line:
            facts.append(_parse_relative_fact(line))
        elif " is at " in line:
            facts.append(_parse_location_fact(line))
        else:
            raise ValueError(f"line is not a fact: {line}")
    return facts


def _find_location(facts_lookup: Mapping[str, list[Fact]], id: str) -> tuple[int, int]:
    id_facts = facts_lookup[id]
    print(f"finding location for {id=} | {id_facts}")
    for f in id_facts:
        if f.kind == FactKind.Location:
            assert isinstance(f, LocationFact)
            return f.coords
    for f in id_facts:
        if f.kind == FactKind.Relative:
            assert isinstance(f, RelativeFact)
            other_loc = _find_location(facts_lookup=facts_lookup, id=f.other_id)
            new_loc = (
                other_loc[0] + f.coords_translation[0],
                other_loc[1] + f.coords_translation[1],
            )
            new_fact = LocationFact(id=id, coords=new_loc)
            facts_lookup[id].append(new_fact)
            return new_fact.coords
    for f in id_facts:
        if f.kind == FactKind.Between:
            assert isinstance(f, BetweenFact)
            other_id1, other_id2 = f.other_ids
            other_loc1 = _find_location(facts_lookup, other_id1)
            other_loc2 = _find_location(facts_lookup, other_id2)
            new_loc = (
                (other_loc1[0] + other_loc2[0]) // 2,
                (other_loc1[1] + other_loc2[1]) // 2,
            )
            new_fact = LocationFact(id=id, coords=new_loc)
            facts_lookup[id].append(new_fact)
            return new_fact.coords
    raise ValueError(f"could not find location for ID: {id}")


def solve_part1(program: str) -> tuple[int, int]:
    facts = _parse_input(program)
    # for f in facts[:10]:
    #     print(f)

    facts_lookup: dict[str, list[Fact]] = defaultdict(list)
    for fact in facts:
        facts_lookup[fact.id].append(fact)

    return _find_location(facts_lookup, "SHOVEL")


def solve_part2(program: str) -> tuple[int, int]:
    facts = _parse_input(program)
    # for f in facts[:10]:
    #     print(f)

    facts_lookup: dict[str, list[Fact]] = defaultdict(list)
    for fact in facts:
        facts_lookup[fact.id].append(fact)

    return _find_location(facts_lookup, "X")

    # X is between RWGT and DTMV
    # WF is between BDBQM and RWGT
    # JBSRH is between NVN and BDBQM


def main() -> None:
    input_file = Path(__file__).parent / "input.txt"
    input_str = input_file.read_text()

    t1 = time.perf_counter_ns()

    part01 = solve_part1(input_str)
    part02 = solve_part2(input_str)

    t2 = time.perf_counter_ns()

    print(f"Part 1: {part01[0]},{part01[1]}")
    print(f"Part 2: {part02[0]},{part02[1]}")

    print(f"Time: {(t2 - t1) / 1_000_000:.3f}ms")


if __name__ == "__main__":
    main()
