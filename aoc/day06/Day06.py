from collections import defaultdict,deque
from math import isqrt

from aoc.Day import Day


class Day06(Day):
    day = "06"
    use_dummy = False

    def convert(self, lines):
        graph = defaultdict(set)
        for line in lines:
            line = line.strip()
            if not line:
                continue
            a, _, rest = line.partition("-")
            for b in filter(None, rest.split(",")):
                graph[a].add(b)
                graph[b].add(a)

        return dict(graph)

    @staticmethod
    def shortest_distances(graph, start):
        dists = {start: 0}
        queue = deque([start])

        while queue:
            n = queue.popleft()
            for neighbor in graph[n]:
                if neighbor not in dists:
                    dists[neighbor] = dists[n] + 1
                    queue.append(neighbor)

        return dists

    def run1(self):
        graph = self.convert(self.lines)
        n = isqrt(len(graph))
        corners = [v for v in graph if len(graph[v]) == 2]

        dA = self.shortest_distances(graph, corners[0])
        B = next(c for c in corners if dA[c] == n - 1)
        dB = self.shortest_distances(graph, B)

        return next(v for v in graph if dA[v] == dB[v] == n - 1)

    def run2(self):
        def rc(A, B, light):
            a, b = c_dists[A][light], c_dists[B][light]
            return (a + b - (n - 1)) // 2, (a - b + (n - 1)) // 2

        def matches(A, B):
            r1, c1 = rc(A, B, '1')
            x1, y1 = placements['1']
            for k in ('2', '3'):
                r, c = rc(A, B, k)
                x, y = placements[k]
                if (c - c1, r - r1) != (x - x1, y - y1):
                    return False
            return True

        placements = {
            '1': (47,30),
            '2': (29,59),
            '3': (56,35),
        }
        query = '2026'

        graph = self.convert(self.lines)
        corners = [v for v in graph if len(graph[v]) == 2]
        n = isqrt(len(graph))
        c_dists = { c : self.shortest_distances(graph, c) for c in corners}
        edges = [(x, y) for x in corners for y in corners if c_dists[x][y] == n-1]
        origin = next(e for e in edges if matches(*e))
        r1, c1 = rc(origin[0], origin[1], '1')
        rq, cq = rc(origin[0], origin[1], query)
        x1, y1 = placements['1']

        return x1 + (cq - c1), y1 + (rq - r1)
