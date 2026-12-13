import pytest

from aoc26 import util


def test_table_adjacent() -> None:
    table = util.make_table(5, 5, lambda r, c: r * 5 + c)

    for r in range(len(table) + 1):
        for c in range(len(table[0]) + 1):
            try:
                util.table_adjacent(table, (r, c))
            except IndexError as e:
                pytest.fail(f'IndexError on position ({r}, {c}): {e}')
