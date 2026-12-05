import sys
from collections.abc import Iterable

from aoc26 import main_factory

PATTERN: str = 'roygbv'

def calc_dist(program: Iterable[str], pattern: str) -> int:
    plen: int = len(pattern)
    idxmap: dict[str, int] = {i:n for n, i in enumerate(pattern)}

    pos: str = 'r'
    dist: int = 0

    for i in program:
        i_n, p_n = idxmap[i], idxmap[pos]
        dist += i_n - p_n + (plen if i_n <= p_n else 0)
        pos = i

    return dist

def solve(puzzle_input: str) -> int:
    return calc_dist(puzzle_input, PATTERN)

def solve2(puzzle_input: str) -> int:
    plen: int = len(PATTERN)

    # Any 'r's need to go at the front, since we're doing a reverse sort use falsiness of 0 to give it the largest
    # possible value to sort by
    return calc_dist(sorted(puzzle_input, key=lambda i: PATTERN.index(i) or plen, reverse=True), PATTERN)

main = main_factory(solve, solve2)

if __name__ == '__main__':
    sys.exit(main())
