import sys
from typing import Self

from aoc26 import main_factory
from aoc26.util import Tuple4


class Light:
    __slots__ = (
        'connections',
        'id',
    )

    id: int
    connections: set['Light']

    def __init__(self, id: int) -> None:
        self.id = id
        self.connections = set()

    def __repr__(self) -> str:
        return f'{self.__class__.__name__}(id={self.id}, connections={[l.id for l in self.connections]})'

    def __eq__(self, other: object) -> bool:
        if isinstance(other, Light):
            return self.id == other.id

        return False

    def __hash__(self) -> int:
        return hash((self.__class__, self.id))

    @property
    def is_corner(self) -> bool:
        return len(self.connections) == 2

    @property
    def is_edge(self) -> bool:
        return len(self.connections) in [2, 3]

    def connect(self, *lights: Self) -> None:
        for l in lights:
            self.connections.add(l)
            l.connections.add(self)

def find_edges(corner: Light) -> Tuple4[list[Light]]:
    if not corner.is_corner:
        raise ValueError(f"find_edges() parameter 'corner' a corner node: {corner!r}")

    edges: Tuple4[list[Light]] = ([], [], [], [])

    edges_iter = iter(edges)
    edge: list[Light] | None = next(edges_iter)
    edge_n: int = 0
    node: Light = corner
    prev: Light | None = None

    while edge is not None:
        edge.append(node)
        for choice in node.connections:
            if (prev is not None) and (choice.id == prev.id):
                continue

            if not (choice.is_edge or choice.is_corner):
                continue

            # The current node should be either a corner or edge, so the above checks should have left only one choice
            prev = node
            node = choice

            # If we reached another corner, add the node to the current line and move to the next one
            if choice.is_corner:
                edge.append(node)
                edge = next(edges_iter, None)
                edge_n += 1

            break

    return edges

def find_center(edges: Tuple4[list[Light]]) -> Light:
    start: Light = edges[0][len(edges[0]) // 2]
    steps_to_center: int = len(edges[1]) // 2

    dead: set[int] = set()
    cur: Light = start
    for adj in cur.connections:
        if adj.is_edge:
            dead.add(adj.id)
        else:
            cur = adj

    for _ in range(steps_to_center - 1):
        for adj in cur.connections:
            viable = True
            for adj2 in adj.connections:
                if adj2.id in dead:
                    dead.add(adj.id)
                    viable = False
                    break
            if viable:
                cur = adj

    return cur

def parse_manual_line(line: str, light_map: dict[int, Light]) -> dict[int, Light]:
    light_id, line = line.split('-', maxsplit=1)
    light_id = int(light_id)
    connected: list[int] = [int(i) for i in line.split(',')]

    light_map.setdefault(light_id, Light(light_id)).connect(
        *(light_map.setdefault(i, Light(i)) for i in connected)
    )

    return light_map

def parse_manual(manual: str) -> dict[int, Light]:
    lights: dict[int, Light] = {}

    for ln in manual.splitlines():
        parse_manual_line(ln, lights)

    return lights

def solve(puzzle: str) -> int:
    lights: dict[int, Light] = parse_manual(puzzle)

    return find_center(find_edges(next(l for l in lights.values() if l.is_corner))).id

def solve2(puzzle: str) -> int:
    raise NotImplementedError

main = main_factory(solve, solve2)

if __name__ == '__main__':
    sys.exit(main())
