import sys
import time
from argparse import ArgumentParser, Namespace
from collections.abc import Callable, Iterable
from pathlib import Path
from typing import Any, Protocol

SRC_DIR: Path = Path(__file__).absolute().parent
TOP_DIR: Path = SRC_DIR.parent.parent.parent
INPUT_DIR: Path = TOP_DIR / '_inputs'
SAMPLE_DIR: Path = TOP_DIR / 'samples'

class MainFunc(Protocol):
    def __call__(self, argv: Iterable[str] | None = None) -> int: ...

def get_input(name: str, *, sample: bool = False) -> str:
    fp: Path = ((SAMPLE_DIR if sample else INPUT_DIR) / name).with_suffix('.txt')

    if not fp.is_file():
        raise FileNotFoundError(fp)

    return fp.read_text('utf-8').strip()

def parse_args(argv: Iterable[str] | None = None) -> Namespace:
    parser = ArgumentParser()
    parser.add_argument('-i', type=Path, dest='input_file', required=True,
        help='Path to file containing the puzzle input.')
    parser.add_argument('-2', action='store_true', dest='do_part2',
        help='Solve for part 2 of this day.')

    args = parser.parse_args(argv)

    if (not args.input_file.is_file()) and (args.input_file.name != '-'):
        raise FileNotFoundError(args.input_file)

    return args

def main_factory(p1_solver: Callable[[str], Any], p2_solver: Callable[[str], Any]) -> MainFunc:
    def main(argv: Iterable[str] | None = None) -> int:
        args = parse_args(argv)

        if args.input_file.name == '-':
            with sys.stdin as stream:
                puzzle_input = stream.read().strip()
        else:
            puzzle_input = args.input_file.read_text('utf-8').strip()

        solve = p2_solver if args.do_part2 else p1_solver

        ta = time.perf_counter_ns()
        answer: int = solve(puzzle_input)
        tb = time.perf_counter_ns()

        print(answer)

        print(f'info: took {(tb - ta) / 1e9:.6f}s ({tb - ta}ns)', file=sys.stderr)

        return 0

    return main
