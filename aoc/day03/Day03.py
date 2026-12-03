import bisect
from collections import defaultdict
from itertools import combinations

from aoc.Day import Day


class Day03(Day):
    day = "03"
    use_dummy = False

    def convert(self, lines):
        trees = {(i, j) for i, line in enumerate(lines) for j, val in enumerate(line) if val == '#'}

        forest = defaultdict(list)
        for (i, j) in trees:
            bisect.insort(forest[i], j)

        return trees, forest

    def run1(self):
        trees, forest = self.convert(self.lines)
        count = 0
        for r, cols in forest.items():
            for c1, c2 in combinations(cols, 2):
                d = c2 - c1
                if (r + d, c1) in trees and (r + d, c2) in trees:
                    count += 1

        return count


    def run2(self):
        def swap_and_invert(tpl, first=True):
            return (-tpl[1], tpl[0]) if first else (tpl[1], -tpl[0])

        def add(p, d):
            return p[0] + d[0], p[1] + d[1]

        trees, _ = self.convert(self.lines)
        count = 0
        for x1, x2 in combinations(trees, 2):
            move = (x2[0] - x1[0], x2[1] - x1[1])
            for clockwise in (True, False):
                c = swap_and_invert(move, clockwise)
                if add(x1, c) in trees and add(x2, c) in trees:
                    count += 1

        return count//4
