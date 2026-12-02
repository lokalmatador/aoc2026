from aoc.Day import Day


class Day02(Day):
    day = "02"
    use_dummy = False

    def convert(self, lines):
        return list(lines[0])

    def run1(self):
        pattern = "roygbv"
        distance = 0
        cur = 0

        for i in self.convert(self.lines):
            while True:
                cur = (cur + 1) % len(pattern)
                distance += 1
                if pattern[cur] == i: break

        return distance

    def run2(self):
        locations = "roygbv"
        def forward(a, b):
            return (locations.index(b) - locations.index(a)) % len(locations)

        counts = {}
        for i in self.convert(self.lines):
            counts[i] = counts.get(i, 0) + 1

        distances = {}
        for i, v in enumerate(list(locations)):
            distances[v] = {
                locations[j]: (j - i) % 6 for j in range(6) if i != j
            }

        cur = 'r'
        distance = counts.pop(cur) * len(locations)
        while counts:
            nxt = max(counts, key=lambda k: forward(cur, k))
            distance += forward(cur, nxt)
            distance += (counts.pop(nxt) - 1) * len(locations)
            cur = nxt

        return distance