from template import Day
from itertools import combinations
from Coord import Coord


class Day03(Day):
    def part1(self, lines : list[str]) -> str:
        trees = set()
        for y, line in enumerate(lines):
            for x, c in enumerate(line):
                if c == "#":
                    trees.add(Coord(x,y))
        combos = list(combinations(trees, 2))
        result = 0
        for a, b in combos:
            if a.y == b.y:
                dist = abs(a.x - b.x)
                c = a + Coord(0, dist)
                d = b + Coord(0, dist)
                if c in trees and d in trees:
                    result += 1
                #     print(f"{a} {b} {c} {d}")
        return f"There are {result} aligned squares"


    def part2(self, lines : list[str]) -> str:
        trees = set()
        for y, line in enumerate(lines):
            for x, c in enumerate(line):
                if c == "#":
                    trees.add(Coord(x,y))
        combos = list(combinations(trees, 2))
        squares = set()
        for a, b in combos:
            if a > b:
                a, b = b, a
            offset = b - a
            rotated = Coord(-offset.y,offset.x)
            c = a + rotated
            d = b + rotated
            if c in trees and d in trees:
                squares.add(frozenset((a, b, c, d)))

        return f"There are {len(squares)} squares"