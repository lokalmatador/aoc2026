from aoc.Day import Day

class Day05(Day):
    day = "05"
    use_dummy = False

    def convert(self, lines):
        return lines[0].replace('[', '').replace(']', '').split(' ')

    @staticmethod
    def press(value: int, button: str) -> int:
        s = str(value)
        if button.startswith('*'):
            return value * int(button[1:])
        if button.startswith('/'):
            return value // int(button[1:])
        if '->' in button:
            a, b = button.split('->')
            return int(s.replace(a, b))
        if button == 'oct':
            return int(oct(value)[2:])
        if button == 'bksp':
            return value // 10
        return int(button) if value == 0 else int(s + button)

    def run1(self):
        buttons = self.convert(self.lines)
        seen = {0}
        frontier = {0}
        for _ in range(3):
            frontier = {self.press(v, b) for v in frontier for b in buttons} - seen
            if not frontier:
                break
            seen |= frontier

        return sum(seen)

    def run2(self):
        buttons = self.convert(self.lines)
        seen = {0}
        frontier = {0}
        while True:
            frontier = {n for n in (self.press(v, b) for v in frontier for b in buttons)
                        if len(str(n)) <= 4} - seen
            if not frontier:
                break
            seen |= frontier

        return sum(seen)