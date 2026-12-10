import math
from collections.abc import Sequence
from typing import Protocol, overload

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

def str_at_xy(xy: tuple[int, int], s: str) -> str:
    """Returns the character at a given XY position in ``s`` as if it were a grid, ignoring newlines.

    For the sake of performance, this function assumes that every line in ``s`` is the same length.
    """
    x, y = xy

    return s[s.index('\n') * y + x + y]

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

