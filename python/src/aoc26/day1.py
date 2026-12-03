import operator
import sys
from functools import reduce

from aoc26 import main_factory


def solve(puzzle_input: str, *, part2: bool = False) -> int:
    """Find the three most commonly occurring numbers in the list, and multiply them together."""
    ns: list[int] = [int(ln) for ln in puzzle_input.split('\n') if ln]
    counted: dict[int, int] = {}
    for n in ns:
        if n not in counted:
            counted[n] = ns.count(n)

    return reduce(operator.mul, [k for k, v in sorted(counted.items(), key=lambda i: i[1], reverse=not part2)][:3])

main = main_factory(solve, lambda p: solve(p, part2=True))

if __name__ == '__main__':
    sys.exit(main())
