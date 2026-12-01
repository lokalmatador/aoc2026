from aoc.Day import Day
from functools import reduce
from operator import mul

class Day01(Day):
    day = "01"
    use_dummy = False

    def convert(self, lines):
        return [int(l) for l in lines]


    def solve(self, order):
        counts = {}
        for n in self.convert(self.lines):
            counts[n] = counts.get(n, 0) + 1

        counts = sorted(counts, key=counts.get, reverse=order)[:3]
        return reduce(mul, counts[:3], 1)


    def run1(self):
        return self.solve(True)

    def run2(self):
        return self.solve(False)