import sys
from collections.abc import Sequence

from aoc26 import main_factory

TREE = '#'
GROUND = '.'

def get_column[T](table: Sequence[Sequence[T]], col: int) -> list[T]:
    """Returns a flat list of column values from ``table``."""
    height: int = len(table)

    return [table[row][col] for row in range(height - 1)]

def try_2d_getitem[T](table: Sequence[Sequence[T]], ia: int, ib: int) -> T | None:
    try:
        return table[ia][ib]
    except IndexError:
        return None

def solve(puzzle_input: str) -> int:
    grid: list[str] = puzzle_input.strip().splitlines()

    trees: list[list[tuple[int, int]]] = []
    for y, row in enumerate(grid):
        trees.append(trow := [])
        for x, i in enumerate(row):
            if i == TREE:
                trow.append((x, y))

    squares: int = 0
    for row in trees:
        # Treat each tree as a possible top-left corner
        for (tl_x, tl_y) in row:
            # Check for possible top-right corners
            for (tr_x, tr_y) in [xy for xy in row if xy[0] > tl_x]:
                size: int = tr_x - tl_x

                # Calculate where a bottom-right corner would exist, check if it's a tree
                br_x, br_y = tr_x, tr_y + size
                if try_2d_getitem(grid, br_y, br_x) != TREE:
                    continue

                # Do the same for bottom-left
                bl_x, bl_y = tl_x, tl_y + size
                if try_2d_getitem(grid, bl_y, bl_x) != TREE:
                    continue

                squares += 1

    return squares

def solve2(puzzle_input: str) -> int:
    raise NotImplementedError

main = main_factory(solve, solve2)

if __name__ == '__main__':
    sys.exit(main())
