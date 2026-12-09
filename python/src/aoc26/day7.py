import sys
from abc import ABC, abstractmethod

from aoc26 import main_factory


class PointDef(ABC):
    __slots__ = (
        'args',
        'name',
    )

    name: str
    args: tuple[str, ...]
    """Other names that are used in this point's definition."""

    def __repr__(self) -> str:
        return f'{self.__class__.__name__}(name={self.name!r}, args={self.args!r})'

    @abstractmethod
    def eval(self, defmap: dict[str, 'PointDef'], memo: dict[str, tuple[int, int]] | None = None) -> tuple[int, int]:
        ...

class PointDefIsAt(PointDef):
    __slots__ = (
        'name',
        'xy',
    )

    name: str
    xy: tuple[int, int]

    def __init__(self, name: str, xy: tuple[int, int]) -> None:
        self.name = name
        self.xy = xy
        self.args = ()

    def eval(self, defmap: dict[str, 'PointDef'] | None = None, memo: dict[str, tuple[int, int]] | None = None) \
        -> tuple[int, int]:
        return self.xy

class PointDefIsFrom(PointDef):
    __slots__ = (
        'name',
        'offset',
        'ref',
    )

    name: str
    offset: tuple[int, int]
    ref: str

    def __init__(self, name: str, offset: tuple[int, int], ref: str) -> None:
        self.name = name
        self.offset = offset
        self.ref = ref
        self.args = (ref,)

    def eval(self, defmap: dict[str, 'PointDef'], memo: dict[str, tuple[int, int]] | None = None) -> tuple[int, int]:
        ref = defmap[self.ref].eval(defmap)

        return (ref[0] + self.offset[0], ref[1] + self.offset[1])

class PointDefIsBetween(PointDef):
    __slots__ = (
        'name',
        'ref_a',
        'ref_b',
    )

    name: str
    ref_a: str
    ref_b: str

    def __init__(self, name: str, ref_a: str, ref_b: str) -> None:
        self.name = name
        self.ref_a = ref_a
        self.ref_b = ref_b
        self.args = (ref_a, ref_b)

    def eval(self, defmap: dict[str, PointDef], memo: dict[str, tuple[int, int]] | None = None) -> tuple[int, int]:
        (ref_ax, ref_ay), (ref_bx, ref_by) = (
            defmap[self.ref_a].eval(defmap, memo),
            defmap[self.ref_b].eval(defmap, memo),
        )

        return (
            min(ref_ax, ref_bx) + (max(ref_ax, ref_bx) - min(ref_ax, ref_bx)) // 2,
            min(ref_ay, ref_by) + (max(ref_ay, ref_by) - min(ref_ay, ref_by)) // 2,
        )

PointDefTypes = (PointDefIsAt, PointDefIsFrom, PointDefIsBetween)

def str_to_int_pair(s: str) -> tuple[int, int]:
    a, b = s.split(',', maxsplit=2)

    return (int(a), int(b))

def parse_def(ln: str) -> PointDef:
    if 'is at' in ln:
        name, _, _, xy = ln.split(' ')

        return PointDefIsAt(name, str_to_int_pair(xy))
    if 'is between' in ln:
        name, _, _, ref_a, _, ref_b = ln.split(' ')

        return PointDefIsBetween(name, ref_a, ref_b)
    if 'from' in ln:
        name, _, offset, _, ref = ln.split(' ')

        return PointDefIsFrom(name, str_to_int_pair(offset), ref)

    raise ValueError(f'invalid point definition string: {ln}')

def find_def_line(s: str, name: str) -> str:
    return s[(_t := s.index(f'\n{name}') + 1):s.index('\n', _t)]

def solve(puzzle: str) -> tuple[int, int]:
    defmap: dict[str, PointDef] = {
        (parsed := parse_def(ln)).name:parsed
        for ln in puzzle.splitlines()
    }

    return defmap['SHOVEL'].eval(defmap)

def solve2(puzzle: str) -> tuple[int, int]:
    raise NotImplementedError

main = main_factory(solve, solve2)

if __name__ == '__main__':
    sys.exit(main())
