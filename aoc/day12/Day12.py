import collections
import heapq
from cmath import inf

from aoc.Day import Day

import numpy as np
import re

class Day12(Day):
    day = "12"
    use_dummy = False

    def convert(self, lines):
        ROOM_RE = re.compile(
            r'Room "([^"]+)":\s+'
            r'((?:\S+\n)+)'
            r'\s+'
            r'((?:\S+(?:\n|$))+)'
        )

        def map_(block: str):
            return np.array([list(line) for line in block.split()])

        def paths(grid):
            h, w = grid.shape
            ips = [(0, w // 2), (h - 1, w // 2), (h // 2, 0), (h // 2, w - 1)]
            return ips, [p for s in ips for p in bfs(grid, s, [e for e in ips if e != s])]

        def door_table(doors, paths):
            t = np.full((4, 4), inf)
            np.fill_diagonal(t, 0)
            for p in paths:
                if p is None:
                    continue
                i, j = doors.index(p[0]), doors.index(p[-1])
                t[i, j] = t[j, i] = min(t[i, j], len(p) - 1)
            return t

        def bfs(grid, start, exits):
            h, w = grid.shape
            parent = {start: None}
            queue = collections.deque([start])
            while queue:
                x, y = queue.popleft()
                for nxt in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if (0 <= nxt[0] < h and 0 <= nxt[1] < w
                            and grid[nxt] != "#" and nxt not in parent):
                        parent[nxt] = (x, y)
                        queue.append(nxt)
            result = []
            for e in exits:
                if e in parent:
                    path = [e]
                    while parent[path[-1]] is not None:
                        path.append(parent[path[-1]])
                    result.append(path[::-1])
            return result

        maps = {m[1]: (map_(m[2]), map_(m[3])) for m in ROOM_RE.finditer("\n".join(lines))}
        return { x: (*paths(m), r, door_table(*paths(m))) for x, (r, m) in maps.items()}

    def run1(self):
        templates = self.convert(self.lines)
        patterns = {x: pattern for x, (_, _, pattern, _) in templates.items()}
        tables = {x: table for x, (_, _, _, table) in templates.items()}

        for level in range(9):
            tables = {x: self.combine(patterns[x], tables) for x in patterns}

        return int(tables["T"][2, 3])

    def combine(self, pattern, tables):
        TOP, BOTTOM, LEFT, RIGHT = range(4)
        h, w = pattern.shape
        edges = collections.defaultdict(list)

        for r in range(h):
            for c in range(w):
                room = tables[pattern[r, c]]
                for i in range(4):
                    for j in range(4):
                        if i != j and room[i, j] < inf:
                            edges[(r, c, i)].append(((r, c, j), room[i, j]))

                if c + 1 < w:
                    edges[(r, c, RIGHT)].append(((r, c + 1, LEFT), 1))
                    edges[(r, c + 1, LEFT)].append(((r, c, RIGHT), 1))
                if r + 1 < h:
                    edges[(r, c, BOTTOM)].append(((r + 1, c, TOP), 1))
                    edges[(r + 1, c, TOP)].append(((r, c, BOTTOM), 1))

        outer = [(0, w // 2, TOP), (h - 1, w // 2, BOTTOM),
                 (h // 2, 0, LEFT), (h // 2, w - 1, RIGHT)]

        new = np.full((4, 4), inf)
        for i, src in enumerate(outer):
            dist = {src: 0}
            pq = [(0, src)]
            while pq:
                d, node = heapq.heappop(pq)
                if d > dist[node]:
                    continue
                for nxt, cost in edges[node]:
                    nd = d + cost
                    if nd < dist.get(nxt, inf):
                        dist[nxt] = nd
                        heapq.heappush(pq, (nd, nxt))
            for j, dst in enumerate(outer):
                new[i, j] = dist.get(dst, inf)

        return new

    def run2(self):
        return ""
