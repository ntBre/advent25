import re
from pathlib import Path

RE = re.compile(r"([RL])(\d+)")

p = Path("data/01/input.txt")
data = p.read_text()


class Int:
    inner: int
    wrapped: int
    bound: int

    def __init__(self):
        self.inner = 50
        self.wrapped = 0
        self.bound = 100

    def __iadd__(self, other):
        while other > 0:
            self.inner += 1
            other -= 1

            if self.inner == self.bound:
                print("\twrapped")
                self.wrapped += 1
                self.inner = 0

        return self

    def __isub__(self, other):
        if self.inner == 0:
            self.inner = self.bound

        while other > 0:
            self.inner -= 1
            other -= 1

            if self.inner == -1:
                print("\twrapped")
                self.wrapped += 1
                self.inner = self.bound - 1

        if self.inner == 0:
            self.wrapped += 1

        return self


init = Int()
count = 0

for d in data.splitlines():
    if m := RE.match(d):
        print(d, m[1], m[2])
        direction = m[1]
        amount = int(m[2])
        if direction == "R":
            init += amount
        elif direction == "L":
            init -= amount
        else:
            raise ValueError(direction)
    else:
        raise ValueError(d)

    print("\t", init.inner, sep="")

print(init.wrapped)


# 6911 is too high
