import re
from pathlib import Path

RE = re.compile(r"([RL])(\d+)")

p = Path("data/01/input.txt")
data = p.read_text()

init = 50
count = 0

for d in data.splitlines():
    if m := RE.match(d):
        direction = m[1]
        amount = int(m[2])
        # print(d, m[1], m[2])
        if direction == 'R':
            init += amount
        elif direction == 'L':
            init -= amount
        else:
            raise ValueError(direction)
    else:
        raise ValueError(d)

    init %= 100

    if init == 0:
        count += 1

print(count)
