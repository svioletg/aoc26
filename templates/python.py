import sys

from aoc26 import main_factory


def solve(puzzle: str) -> int:
    raise NotImplementedError

def solve2(puzzle: str) -> int:
    raise NotImplementedError

main = main_factory(solve, solve2)

if __name__ == '__main__':
    sys.exit(main())
