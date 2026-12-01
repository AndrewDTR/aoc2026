from collections import Counter
from functools import reduce

with open("input.txt", "r") as f:
    puzzle = f.read().splitlines()

counter = Counter(puzzle)
sort = sorted(counter.items(), key=lambda x: x[1])

val = reduce(lambda x, y: x * y, [int(sort[i][0]) for i in range(3)])

print(val)
