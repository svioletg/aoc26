import sys
from copy import deepcopy
from enum import IntEnum, StrEnum
from functools import reduce
from operator import add, or_

from aoc26 import main_factory
from aoc26.util import Tuple4, map_table, str_to_table, table_adjacent


class TraceChar(StrEnum):
    H = '-'
    V = '|'
    TL = 'F'
    TR = '7'
    BL = 'L'
    BR = 'J'
    OB = '#'
    D = '.'

TRACE_TIME: dict[str, int] = {
    TraceChar.OB.value: 0,
    TraceChar.D.value: 0,
    TraceChar.V.value: 2,
    TraceChar.H.value: 3,
    TraceChar.TL.value: 5,
    TraceChar.TR.value: 7,
    TraceChar.BL.value: 11,
    TraceChar.BR.value: 13,
}

class TraceFlag(IntEnum):
    H = 1
    V = 2
    TL = 4
    TR = 8
    BL = 16
    BR = 32

TRACE_FLAG_ALL: int = reduce(or_, TraceFlag)

CONNECTS_ABOVE: int = TraceFlag.V | TraceFlag.BL | TraceFlag.BR
BLOCKS_ABOVE: int = CONNECTS_ABOVE ^ TRACE_FLAG_ALL

CONNECTS_RIGHT: int = TraceFlag.H | TraceFlag.TL | TraceFlag.BL
BLOCKS_RIGHT: int = CONNECTS_RIGHT ^ TRACE_FLAG_ALL

CONNECTS_BELOW: int = TraceFlag.V | TraceFlag.TL | TraceFlag.TR
BLOCKS_BELOW: int = CONNECTS_BELOW ^ TRACE_FLAG_ALL

CONNECTS_LEFT: int = TraceFlag.H | TraceFlag.TR | TraceFlag.BR
BLOCKS_LEFT: int = CONNECTS_LEFT ^ TRACE_FLAG_ALL

def flags_from_char(char: str) -> int:
    if char == TraceChar.OB:
        return 0

    if char == TraceChar.D:
        return TRACE_FLAG_ALL

    return TraceFlag[TraceChar(char).name].value

def char_from_flags(flags: int) -> str:
    try:
        return TraceChar[TraceFlag(flags).name].value
    except ValueError:
        return TraceChar.D.value

def trace_options(trace: int, adj: Tuple4[int]) -> int:
    """Returns which traces a damaged trace could be replaced with, based on adjacent traces' flags.

    If ``trace`` is not a damaged trace, :data:`TraceFlag.NONE` is returned, indicating it should be left as-is.
    """
    if not trace:
        return 0

    top, right, bottom, left = adj
    options = trace

    if (top & (top - 1)) == 0:
        options ^= (options & (BLOCKS_ABOVE if top & CONNECTS_BELOW else CONNECTS_ABOVE))
    if (right & (right - 1)) == 0:
        options ^= (options & (BLOCKS_RIGHT if right & CONNECTS_LEFT else CONNECTS_RIGHT))
    if (bottom & (bottom - 1)) == 0:
        options ^= (options & (BLOCKS_BELOW if bottom & CONNECTS_ABOVE else CONNECTS_BELOW))
    if (left & (left - 1)) == 0:
        options ^= (options & (BLOCKS_LEFT if left & CONNECTS_RIGHT else CONNECTS_LEFT))

    return options

def repair_board(board: list[list[str]], board_flags: list[list[int]]) -> list[list[str]]:
    new_board: list[list[str]] = deepcopy(board)

    for r, (row_char, row_flags) in enumerate(zip(board, board_flags, strict=True)):
        for c, (char, flags) in enumerate(zip(row_char, row_flags)):
            if char != TraceChar.D.value:
                continue

            # Check if power of 2, single bit is set
            if (flags & (flags - 1)) == 0:
                new_board[r][c] = char_from_flags(flags)

    return new_board

def calc_trace_cost(trace: str, pos: tuple[int, int]) -> int:
    return TRACE_TIME[trace] * ((pos[0] + 1) + (pos[1] * 1000))

def calc_board_cost(board: list[list[str]]) -> int:
    return reduce(add, [calc_trace_cost(trace, (r, c)) for r, row in enumerate(board) for c, trace in enumerate(row)])

def solve(puzzle: str) -> int:
    board: list[list[str]] = str_to_table(puzzle)
    board_flags: list[list[int]] = map_table(flags_from_char, board)

    while True:
        changed: bool = False
        for r, row in enumerate(board):
            for c, trace in enumerate(row):
                if trace != TraceChar.D:
                    continue

                flags = board_flags[r][c]
                new_flags = trace_options(flags, table_adjacent(board_flags, (r, c), 0))

                # Skip the equality check if we already flagged as changed
                if (not changed) and (flags != new_flags):
                    changed = True
                board_flags[r][c] = new_flags

        if not changed:
            break

    return calc_board_cost(repair_board(board, board_flags))

def solve2(puzzle: str) -> int:
    raise NotImplementedError

main = main_factory(solve, solve2)

if __name__ == '__main__':
    sys.exit(main())
