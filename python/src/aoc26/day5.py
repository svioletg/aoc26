import re
import sys
from collections.abc import Callable, Iterable
from enum import IntEnum
from itertools import product
from typing import Self

from aoc26 import main_factory


class InstructionType(IntEnum):
    APPEND = 0
    MULTIPLY = 1
    DIVIDE = 2
    REPLACE = 3
    OCTAL = 4
    BACKSPACE = 5

class Instruction:
    __slots__ = (
        'args',
        'can_start',
        'func',
        't',
    )

    args: tuple[str, ...]
    can_start: bool
    """Whether this instruction can start a sequence and result in a non-zero value.

    In other words, if ``can_start`` is ``False``, then ``instruction(0)`` returns ``0``.
    """
    t: InstructionType
    func: Callable[[int], int]

    def __init__(self, t: InstructionType, func: Callable[[int], int], args: tuple[str, ...]) -> None:
        self.args = args
        self.func = func
        self.t = t

        self.can_start = (t is InstructionType.APPEND) or (t is InstructionType.REPLACE and args[0] == '0')

    def __repr__(self) -> str:
        return f'Instruction<{self.t.name}{self.args}>({self.func})'

    def __call__(self, value: int) -> int:
        return self.func(value)

    @classmethod
    def from_str(cls, s: str) -> Self:
        if s.isdigit():
            return cls(InstructionType.APPEND, lambda v: mw_append(v, s), (s,))

        match s:
            case 'oct':
                return cls(InstructionType.OCTAL, mw_octal, ())
            case 'bksp':
                return cls(InstructionType.BACKSPACE, mw_backspace, ())

        match s[0]:
            case '*':
                if not (num := s[1:]).isdigit():
                    raise ValueError(f"expected integer after '*' symbol: {s}")

                return cls(InstructionType.MULTIPLY, lambda v: mw_multiply(v, num), (num,))
            case '/':
                if not (num := s[1:]).isdigit():
                    raise ValueError(f"expected integer after '/' symbol: {s}")

                return cls(InstructionType.DIVIDE, lambda v: mw_divide(v, num), (num,))
            case a if a.isdigit():
                if '->' not in s:
                    raise ValueError(f"expected '->' after integer for replace instruction: {s}")
                b: str = s[3]

                return cls(InstructionType.REPLACE, lambda v: mw_replace(v, a, b), (a, b))

        raise ValueError(f'failed to parse button string: {s}')

def mw_append(value: int, a: str) -> int:
    return int(str(value) + a)

def mw_multiply(value: int, a: str) -> int:
    return value * int(a)

def mw_divide(value: int, a: str) -> int:
    return value // int(a)

def mw_replace(value: int, a: str, b: str) -> int:
    return int(str(value).replace(a, b))

def mw_octal(value: int) -> int:
    return int(oct(value).removeprefix('0o'))

def mw_backspace(value: int) -> int:
    return divmod(value, 10)[0]

def run(instructions: Iterable[Callable[[int], int]], initial: int) -> int:
    n: int = initial

    for i in instructions:
        n = i(n)

    return n

#####

def solve(puzzle: str) -> int:
    buttons: list[Instruction] = [Instruction.from_str(i) for i in re.findall(r'\[(.+?)\]', puzzle)]
    sequences: list[tuple[Instruction, ...]] = [p for n in range(1, 4) for p in product(buttons, repeat=n)]
    print(f'info: {len(sequences)} sequences', file=sys.stderr)
    outcomes: set[int] = set()

    for seq in sequences:
        outcomes.add(run(seq, 0))

    return sum(outcomes)

def solve2(puzzle: str) -> int:
    raise NotImplementedError

main = main_factory(solve, solve2)

if __name__ == '__main__':
    sys.exit(main())
