from aoc.Day import Day

class Day04(Day):
    day = "04"
    use_dummy = False

    def convert(self, lines):
        return lines

    def fits(self, barcode, p):
        seen = [None] * p
        for i, c in enumerate(barcode):
            if c == '?': continue
            if seen[i % p] is None: seen[i % p] = c
            elif seen[i % p] != c: return False

        return True

    def run1(self):
        count = 0
        for barcode in self.convert(self.lines):
            for p in range(1, len(barcode) + 1):
                if self.fits(barcode, p):
                    count += p
                    break

        return count

    def run2(self):
        barcode = ''.join(self.convert(self.lines))
        for p in range(1, len(barcode) + 1):
            if self.fits(barcode, p):
                return p
