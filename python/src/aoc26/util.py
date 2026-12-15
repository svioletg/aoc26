import math
import re
from collections.abc import Callable, Generator, Sequence
from functools import cache
from typing import Any, Protocol, overload

type Tuple2[T] = tuple[T, T]
type Tuple3[T] = tuple[T, T, T]
type Tuple4[T] = tuple[T, T, T, T]

class SupportsGetItem[K, V](Protocol):
    def __getitem__(self, key: K, /) -> V: ...

def ndigits(n: int) -> int:
    """Returns the number of digits in an integer."""
    if (n == 0) or (abs(n) == 1):
        return 1

    return math.ceil(math.log10(abs(n)))

def expect[T](value: T | None) -> T:
    """Raises :class:`ValueError` if ``value`` is ``None``, otherwise returns ``value``."""
    if value is None:
        raise ValueError(None)

    return value

def get_column[T](table: Sequence[Sequence[T]], col: int) -> list[T]:
    """Returns a flat list of column values from ``table``."""
    height: int = len(table)

    return [table[row][col] for row in range(height - 1)]

def iter_table[T](table: Sequence[Sequence[T]]) -> Generator[tuple[T, int, int]]:
    """Iterates over ``table`` and yields a tuple of the current item, its row index, and its column index.

    .. note::
        This function is measurably slower than using a plain nested for-loop with the equivalent code, and is
        generally only preferred for shorthand in testing.
    """
    for r, row in enumerate(table):
        for c, i in enumerate(row):
            yield i, r ,c

def make_table[T](height: int, width: int, fill: T | Callable[[int, int], T]) -> list[list[T]]:
    """Constructs a new 2D list of the given height and width, with each cell's value set to ``fill``.

    ``fill`` may be callable, in which case it is called with the current cell's row and column index.
    """
    if isinstance(fill, Callable):
        return [[fill(r, c) for c in range(width)] for r in range(height)]

    return [[fill for _ in range(width)] for _ in range(height)]

def str_at_xy(xy: tuple[int, int], s: str) -> str:
    """Returns the character at a given XY position in ``s`` as if it were a grid, ignoring newlines.

    For the sake of performance, this function assumes that every line in ``s`` is the same length.
    """
    x, y = xy

    return s[s.index('\n') * y + x + y]

@overload
def table_adjacent[T, U](table: Sequence[Sequence[T]], cell: tuple[int, int], default: U) \
    -> Tuple4[T | U]: ...
@overload
def table_adjacent[T](table: Sequence[Sequence[T]], cell: tuple[int, int], default: None = None) \
    -> Tuple4[T | None]: ...
def table_adjacent[T, U](table: Sequence[Sequence[T]], cell: tuple[int, int], default: U | None = None) \
    -> Tuple4[T | U | None]:
    """Returns a tuple of the four cells adjacent to ``cell`` (as ROW, COLUMN or Y, X) in ``table``.

    Returned in clockwise order starting the top, i.e. ``(top, right, bottom, left)``. ``default`` is used where the
    table coordinate would be out of bounds.
    """
    r, c = cell
    h, w = len(table), len(table[0])

    # Check if in bounds
    r_ok = 0 <= r < h
    c_ok = 0 <= c < w

    if (not r_ok) and (not c_ok):
        return (default, default, default, default)

    return (
        table[r_][c] if c_ok and ((r_ := r - 1) >= 0) else default,
        table[r][c_] if r_ok and ((c_ := c + 1) < len(table[0])) else default,
        table[r_][c] if c_ok and ((r_ := r + 1) < len(table)) else default,
        table[r][c_] if r_ok and ((c_ := c - 1) >= 0) else default,
    )

@overload
def table_get[T, U](table: Sequence[Sequence[T]], cell: tuple[int, int], default: U) -> T | U: ...
@overload
def table_get[T](table: Sequence[Sequence[T]], cell: tuple[int, int], default: None = None) -> T | None: ...
def table_get[T, U](table: Sequence[Sequence[T]], cell: tuple[int, int], default: U | None = None) -> T | U | None:
    """Returns the value at ``table[row][column]`` where ``row, column = cell``, ``default`` if out of bounds.

    This function assumes the table has its top-left corner at ``0, 0`` and will consider any negative value out of
    bounds.
    """
    r, c = cell

    if r < 0:
        return default
    if c < 0:
        return default

    try:
        return table[r][c]
    except IndexError:
        return default

def map_table[T, U](fn: Callable[[T], U], table: Sequence[Sequence[T]]) -> list[list[U]]:
    return [[fn(i) for i in row] for row in table]

def show_table(table: Sequence[Sequence[object]]) -> str:
    return '\n'.join(''.join(map(str, row)) for row in table)

def str_to_table(s: str) -> list[list[str]]:
    return [[*i] for i in s.splitlines()]

@overload
def try_getitem[K, V, D](
        obj: SupportsGetItem[K, V],
        key: K,
        default: D,
        e: tuple[type[Exception], ...] | type[Exception] = (IndexError, KeyError),
    ) -> V | D: ...
@overload
def try_getitem[K, V](
        obj: SupportsGetItem[K, V],
        key: K,
        default: None = None,
        e: tuple[type[Exception], ...] | type[Exception] = (IndexError, KeyError),
    ) -> V | None: ...

def try_getitem[K, V, D](
        obj: SupportsGetItem[K, V],
        key: K,
        default: D | None = None,
        e: tuple[type[Exception], ...] | type[Exception] = (IndexError, KeyError),
    ) -> V | D | None:
    try:
        return obj[key]
    except e:
        return default
