from collections import Counter
from functools import reduce

with open("input.txt", "r") as f:
    puzzle = f.read().splitlines()

counter = Counter(puzzle)

val = reduce(lambda x, y: x * y, [int(i[0]) for i in counter.most_common(3)])

print(val)
