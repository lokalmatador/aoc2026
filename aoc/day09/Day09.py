from aoc.Day import Day


DIRS = {'N': (-1, 0), 'S': (1, 0), 'W': (0, -1), 'E': (0, 1)}
OPP = {'N': 'S', 'S': 'N', 'W': 'E', 'E': 'W'}
SHAPES = {'|': {'N', 'S'}, '-': {'W', 'E'}, 'F': {'S', 'E'}, '7': {'S', 'W'}, 'L': {'N', 'E'}, 'J': {'N', 'W'}}
COST = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}


class Day09(Day):
    day = "09"
    use_dummy = False

    def convert(self, lines):
        return {(i,j) : v for i, line in enumerate(lines) for j, v in enumerate(line)}


    def deduce(self, grid, pos, all=False):
        r, c = pos
        must, cannot = set(), set()
        for d, (dr, dc) in DIRS.items():
            n = grid.get((r + dr, c + dc))
            if n is None or n == '#':
                cannot.add(d)
            elif n in SHAPES:
                (must if OPP[d] in SHAPES[n] else cannot).add(d)

        cands = [s for s, conn in SHAPES.items() if must <= conn and not (conn & cannot)]

        if all:
            return cands

        return cands[0] if len(cands) == 1 else None


    def run1(self):
        grid = self.convert(self.lines)
        found = True

        while found:
            found = False
            for pos in [p for p, v in grid.items() if v == '.']:
                s = self.deduce(grid, pos)
                if s:
                    grid[pos] = s[0]
                    found = True

        return sum(COST[v] * (1 + r + 1000 * c)  for (r, c), v in grid.items() if v in COST)


    def solve(self, grid):
        cells = {p for p, v in grid.items() if v != '#'}
        nb = lambda p, d: (p[0] + DIRS[d][0], p[1] + DIRS[d][1])
        edge = {}
        for p in cells:
            for d in DIRS:
                q = nb(p, d)
                if (p, d) not in edge:
                    edge[p, d] = edge[q, OPP[d]] = None if q in cells else False
        end = {p: p for p in cells}
        yes_total = 0

        def set_edge(p, d, v):
            nonlocal yes_total
            q = nb(p, d)
            edge[p, d] = edge[q, OPP[d]] = v
            if v:
                yes_total += 1
                a, b = end[p], end[q]
                end[a], end[b] = b, a

        for p in cells:
            if grid[p] in SHAPES:
                for d in DIRS:
                    if edge[p, d] is None:
                        set_edge(p, d, d in SHAPES[grid[p]])

        changed = True
        while changed:
            changed = False
            for p in cells:
                yes = [d for d in DIRS if edge[p, d]]
                unk = [d for d in DIRS if edge[p, d] is None]
                for d in unk:
                    if len(yes) == 2:
                        v = False
                    elif len(yes) + len(unk) == 2:
                        v = True
                    elif len(yes) == 1 and end[p] == nb(p, d) and yes_total + 1 < len(cells):
                        v = False
                    else:
                        continue
                    set_edge(p, d, v)
                    changed = True
                    break

        return {p: next(s for s, c in SHAPES.items() if c == {d for d in DIRS if edge[p, d]})
                for p in cells}


    def run2(self):
        grid = self.solve(self.convert(self.lines))
        return sum(COST[v] * (1 + r + 1000 * c)  for (r, c), v in grid.items() if v in COST)
