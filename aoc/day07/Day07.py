from aoc.Day import Day

import re
import numpy as np

class Day07(Day):
    day = "07"
    use_dummy = False


    def convert(self, lines):
        pattern = re.compile(
            r"^(\w+) is (?:"
            r"at ([+-]?\d+),([+-]?\d+)"
            r"|([+-]?\d+),([+-]?\d+) from (\w+)"
            r"|between (\w+) and (\w+)"
            r")$"
        )

        instructions = {}
        for line in lines:
            m = pattern.match(line.strip())
            id_, ax, ay, dx, dy, ref, a, b = m.groups()
            if ax is not None:
                instructions.setdefault(id_, []).append(("at", (int(ax), int(ay))))
            elif dx is not None:
                instructions.setdefault(id_, []).append(("from", (ref, (int(dx), int(dy)))))
            else:
                instructions.setdefault(id_, []).append(("between", (a, b)))

        return instructions


    @staticmethod
    def locate(rules, target):
        cache, visiting = {}, set()

        def pos(name):
            if name in cache:
                return cache[name]
            if name in visiting:
                return None
            visiting.add(name)

            result = None
            for kind, payload in rules.get(name, []):
                if kind == "at":
                    p = payload
                elif kind == "from":
                    ref, (dx, dy) = payload
                    r = pos(ref)
                    p = None if r is None else (r[0] + dx, r[1] + dy)
                else:
                    a, b = pos(payload[0]), pos(payload[1])
                    p = None if a is None or b is None else ((a[0] + b[0]) // 2, (a[1] + b[1]) // 2)

                if p is not None:
                    result = p
                    break

            visiting.discard(name)
            if result is not None:
                cache[name] = result
            return result

        return pos(target), cache


    @staticmethod
    def solve(rules, target):
        idx, rows, cols, vals, b = {}, [], [], [], []

        def add(r, name, v):
            rows.append(r)
            cols.append(idx.setdefault(name, len(idx)))
            vals.append(v)

        eqs = ((name, kind, p) for name, rl in rules.items() for kind, p in rl)
        for r, (name, kind, p) in enumerate(eqs):
            add(r, name, 1)
            if kind == "at":
                b.append(p)
            elif kind == "from":
                add(r, p[0], -1)
                b.append(p[1])
            else:  # between
                add(r, p[0], -0.5)
                add(r, p[1], -0.5)
                b.append((0, 0))

        A = np.zeros((len(b), len(idx)))
        np.add.at(A, (rows, cols), vals)
        b = np.asarray(b, float)

        U, s, Vt = np.linalg.svd(A, full_matrices=False)
        rank = int((s > s[0] * max(A.shape) * np.finfo(float).eps).sum())
        sol = Vt[:rank].T @ ((U[:, :rank].T @ b) / s[:rank, None])

        t = idx[target]
        residual = np.abs(A @ sol - b).max()
        determined = np.isclose(Vt[:rank, t] @ Vt[:rank, t], 1)
        return tuple(sol[t]), residual, determined


    def run1(self):
        instructions = self.convert(self.lines)
        return self.locate(instructions, "SHOVEL")[0]


    def run2(self):
        instructions = self.convert(self.lines)
        pos, residual, determined = self.solve(instructions, "X")
        return tuple(round(v) for v in pos)
