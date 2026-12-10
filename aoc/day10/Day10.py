import collections

from aoc.Day import Day

from itertools import groupby
import functools, heapq


class Day10(Day):
    day = "10"
    use_dummy = False

    def convert(self, lines):
        regions = [l for l in (list(g) for _, g in groupby(lines, key=''.__ne__))]
        while [''] in regions:
            del regions[regions.index([''])]

        def parse(region):
            return {(x, y) : v for x, row in enumerate(region) for y, v in enumerate(row)}

        return [parse(r) for r in regions]


    def bfs(self, grid, start):
        queue = collections.deque([[(start, '')]])
        seen = set([start])

        while queue:
            path = queue.popleft()
            x, y = path[-1][0]
            if grid[(x,y)] == "S":
                return path
            for x2, y2, d in ((x + 1, y, 'D'), (x - 1, y, 'U'), (x, y + 1, 'R'), (x, y - 1, 'L')):
                if 0 <= x2 and 0 <= y2 and grid[(x2, y2)] != "#" and (x2, y2) not in seen:
                    queue.append(path + [((x2, y2), d)])
                    seen.add((x2, y2))


    def synced_bfs(self, grid, starts):
        def step(states, dx, dy):
            return tuple(n if grid[(n := (x + dx, y + dy))] != "#" else (x, y)
                         for x, y in states)

        @functools.cache
        def d(p):
            return len(self.bfs(grid, p)) - 1

        starts = tuple(starts)
        heap = [(max(map(d, starts)), 0, starts)]
        seen = set()

        while heap:
            _, dist, states = heapq.heappop(heap)
            if states in seen:
                continue
            seen.add(states)
            if all(grid[p] == "S" for p in states):
                return dist
            for delta in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                new = step(states, *delta)
                if new not in seen:
                    heapq.heappush(heap, (dist + 1 + max(map(d, new)), dist + 1, new))


    def run1(self):
        res = 1
        for region in self.convert(self.lines):
            robots = [pos for pos, v in region.items() if v == '@']
            res *= sum([len(self.bfs(region, robot)) - 1 for robot in robots])

        return res


    def run2(self):
        res = 1
        for region in self.convert(self.lines):
            robots = [pos for pos, v in region.items() if v == '@']
            res *= self.synced_bfs(region, robots)

        return res
