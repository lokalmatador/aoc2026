from aoc.Day import Day

import re
from cmath import inf

class Day11(Day):
    day = "11"
    use_dummy = False


    def convert(self, lines):
        pat = re.compile(r'^acc = (acc \+ -?\d+|-?\d+ - acc)(?: if (acc [<>]=? -?\d+))?$')
        return [pat.match(line.strip()).groups() for line in lines]


    def run1(self):
        acc = 2026
        for expr, cond in self.convert(self.lines):
            if cond is None or eval(cond):
                acc = eval(expr)

        return acc


    def run2(self):
        def invert(expr_):
            return expr_.replace(' + ', ' - ', 1) if ' + ' in expr_ else expr_.replace(' - ', ' + ', 1) if expr_.startswith('acc') else expr_


        def overlap(a, b):
            lo_, hi_ = max(a[0], b[0]), min(a[1], b[1])
            return (lo_, hi_) if lo_ <= hi_ else None

        def merge(intervals):
            out = []
            for lo, hi in sorted(intervals):
                if out and lo <= out[-1][1] + 1:
                    out[-1] = (out[-1][0], max(out[-1][1], hi))
                else:
                    out.append((lo, hi))
            return out


        inputs = [(2026, 2026)]
        for expr, cond in reversed(self.convert(self.lines)):
            new = []
            for lo, hi in inputs:
                acc = lo
                r1 = eval(invert(expr))
                acc = hi
                r2 = eval(invert(expr))
                r1, r2 = min(r1, r2), max(r1, r2)

                if not cond:
                    new.append((r1, r2))

                if not cond:
                    new.append((min(r1, r2), max(r1, r2)))
                else:
                    _, op, t = cond.split()
                    true_range = (-inf, int(t) - 1) if op == "<" else (int(t) + 1, +inf)
                    false_range = (int(t), +inf) if op == "<" else (-inf, int(t))
                    if (skipped := overlap((lo, hi), false_range)) is not None:
                        new.append(skipped)
                    if (applied := overlap((r1, r2), true_range)) is not None:
                        new.append(applied)

            inputs = merge(new)

        return sum(hi - lo + 1 for lo, hi in inputs)