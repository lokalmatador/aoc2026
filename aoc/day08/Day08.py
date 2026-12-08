from aoc.Day import Day

from math import isqrt


class Day08(Day):
    day = "08"
    use_dummy = False

    def convert(self, lines):
        seed = lines[0].split(": ")[1]
        start = int(lines[1].split(": ")[1])
        l = int(lines[2].split(": ")[1])

        return seed, start, l


    @staticmethod
    def t(n, l0):
        return l0 + n * (n - 1) // 2


    @staticmethod
    def find_block(p: int, l0: int):
        n = (1 + isqrt(1 + 8 * (p - l0))) // 2
        while Day08.t(n, l0) > p:
            n -= 1
        while Day08.t(n + 1, l0) <= p:
            n += 1
        return n, p - Day08.t(n, l0)


    @staticmethod
    def letter_at(p, seed):
        l0 = len(seed)
        while p >= l0:
            n, j = Day08.find_block(p, l0)
            p = 2 * n - 2 - j
        return seed[p]


    def run1(self):
        seed, start, l = self.convert(self.lines)
        pw = ""
        for i in range(start-1, start-1+l):
            pw += Day08.letter_at(i, seed)
        return pw


    def run2(self):
        seed, start, l = self.convert(self.lines)
        start += 100000000000000
        pw = ""
        for i in range(start - 1, start - 1 + l):
            pw += Day08.letter_at(i, seed)
        return pw






