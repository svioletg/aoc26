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

C_RESET: str = '\033[0m'

ANSI_COLORS_3BIT: dict[str, int] = {
    'black': 30,
    'red': 31,
    'green': 32,
    'yellow': 33,
    'blue': 34,
    'magenta': 35,
    'purple': 35,
    'cyan': 36,
    'white': 37,
}

ANSI_STYLES: dict[str, int] = {
    'reset': 0,
    'bold': 1,
    'dim': 2,
    'italic': 3,
    'invert': 7,
    'strike': 9,
}

@cache
def _parse_color_str(name: str, *, bg: bool = False) -> str:
    *style, name = [i for i in name.split(' ') if i]

    if bg and style:
        raise ValueError(f'cannot specify a style for a background color: {style} {name}')

    if name.startswith('#'):
        if len(hexcode := name.removeprefix('#')) != 6:
            raise ValueError(f"expected 6-character hexcode following '#': {name}")

        rgb = int(hexcode, 16)
        r, g, b = (
            (rgb & 0xff0000) >> 16,
            (rgb & 0xff00) >> 8,
            rgb & 0xff,
        )

        return f'\033[{48 if bg else 38};2;{r};{g};{b}m'

    style = ';'.join(str(ANSI_STYLES[i]) for i in style)

    if style:
        return f'\033[{style};{ANSI_COLORS_3BIT[name] + (10 if bg else 0)}m'

    return f'\033[{ANSI_COLORS_3BIT[name] + (10 if bg else 0)}m'

@cache
def parse_color_str(name: str) -> str:
    """Parses a color name into an ANSI escape sequence.

    ``style`` may be any of:
        - ``reset``
        - ``bold``
        - ``dim``
        - ``italic``
        - ``underline``
        - ``invert``
        - ``strike``

    ``name`` may be any of...
        - ``red``
        - ``green``
        - ``yellow``
        - ``blue``
        - ``purple``
        - ``cyan``
        - ``white``

    ...or a specific hex code starting with ``#``.
    """
    fg, *bg = name.split(' on ', maxsplit=2)

    if fg.startswith('on '):
        bg = [fg.removeprefix('on ')]
        fg = ''
    else:
        fg = _parse_color_str(fg)
    bg = _parse_color_str(bg[0], bg=True) if bg else ''

    return fg + bg

def colored(name: str, s: str, *, match: str | None = None, reset: bool = True) -> str:
    """Returns a string in the given color.

    ``match`` may be specified to only color a specific part of ``s`` matching the given regex.

    :param reset: Whether to include a "reset" escape sequence at the end of the string.
    """
    color_seq: str = parse_color_str(name)

    if match is None:
        return f'{color_seq}{s}{C_RESET if reset else ''}'

    return re.sub(match, color_seq + r'\g<0>' + (C_RESET if reset else ''), s)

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

def table_adjacent_index(cell: tuple[int, int]) -> Tuple4[tuple[int, int]]:
    """Returns orthogonally adjacent ``(row, column)`` tuples to ``cell``, ordered top, right, bottom, left."""
    r, c = cell

    return (
        (r - 1, c),
        (r, c + 1),
        (r + 1, c),
        (r, c - 1),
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

def _show_table_get_highlight(
        i: Any,
        r: int,
        c: int,
        hl_map: dict[tuple[int, int] | Callable[[Any, int, int], bool], str],
        hl_predicates: list[tuple[Callable[[Any, int, int], bool], str]]
    ) -> str:
    hl: str | None

    if not (hl := hl_map.get((r, c))):
        for (fn, color) in hl_predicates:
            if fn(i, r, c):
                hl = color
                break

    return f'{colored(hl, i)}' if hl else str(i)

def show_table[T](
        table: Sequence[Sequence[T]],
        highlight: dict[tuple[int, int] | Callable[[T, int, int], bool], str] | None = None,
        *,
        hsep: str = '',
        vsep: str = '',
    ) -> str:
    if len(hsep) > 1:
        raise ValueError(f"value of 'hsep' must be a single character or empty: {hsep}")

    if len(vsep) > 1:
        raise ValueError(f"value of 'vsep' must be a single character or empty: {vsep}")

    if not highlight:
        if vsep:
            vbar: str = vsep * (len(table[0]) * (2 if hsep else 1) - 1)

            return '\n'.join([*(hsep.join(map(str, row)), vbar) for row in table][:-1])

        return '\n'.join(hsep.join(map(str, row)) for row in table)

    predicates: list[tuple[Callable[[T, int, int], bool], str]] = [
        (k, v) for k, v in highlight.items() if isinstance(k, Callable)
    ]

    return '\n'.join(
        hsep.join([
            _show_table_get_highlight(i, r, c, highlight, predicates)
            for c, i in enumerate(row)
        ])
        for r, row in enumerate(table)
    )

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
