import math
import sys

from aoc26 import main_factory
from aoc26.util import table_adjacent_index, table_get

CHAR_CRYSTAL: str = '#'
CHAR_PATH: str = '.'
CHAR_ROBOT: str = '@'
CHAR_SHELTER: str = 'S'

def get_robots_shelters(region: list[list[str]]) -> tuple[list[tuple[int, int]], list[tuple[int, int]]]:
    return (
        [(r, c) for r, row in enumerate(region) for c, i in enumerate(row) if i == CHAR_ROBOT],
        [(r, c) for r, row in enumerate(region) for c, i in enumerate(row) if i == CHAR_SHELTER],
    )

def _go_branch(
        area: list[list[str]],
        start: tuple[int, int],
        end: tuple[int, int],
        visited: set[tuple[int, int]],
    ) -> int:
    visited.add(start)

    for idx in table_adjacent_index(start):
        if idx == end:
            return 1

        if idx in visited:
            continue

        branch: str | None = table_get(area, idx)
        if branch == CHAR_CRYSTAL:
            continue

        if result := _go_branch(area, idx, end, visited):
            return result + 1

    return 0

def steps_to_shelter(area: list[list[str]], start: tuple[int, int], end: tuple[int, int]) -> int:
    cur = start
    visited: set[tuple[int, int]] = set()

    if cur == end:
        return 0

    return _go_branch(area, cur, end, visited)

def solve(puzzle: str) -> int:
    regions: list[list[list[str]]] = [[[*ln] for ln in r.splitlines()] for r in puzzle.split('\n\n')]

    return math.prod(
        sum(
            steps_to_shelter(region, r, s) for r, s in zip(*get_robots_shelters(region))
        )
        for region in regions
    )

def solve2(puzzle: str) -> int:
    raise NotImplementedError

main = main_factory(solve, solve2)

if __name__ == '__main__':
    sys.exit(main())
