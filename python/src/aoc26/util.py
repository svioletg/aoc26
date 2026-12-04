from collections.abc import Sequence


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
