from collections import Counter

with open("input.txt", "r") as f:
    instructions = f.read()

rainbow = "roygbv"

instruction_counts = Counter(list(instructions))
num_instructions = len(instructions)

count = 0
idx = 0

for _ in range(num_instructions):
    maxx = ("", float("-inf"))

    for option in [k for k, v in instruction_counts.items() if v > 0]:
        if idx < rainbow.index(option):
            maxx = max(maxx, (option, rainbow.index(option) - idx), key=lambda x: x[1])
        else:
            maxx = max(
                maxx, (option, 6 - idx + rainbow.index(option)), key=lambda x: x[1]
            )

    count += maxx[1]
    idx = (idx + maxx[1]) % 6

    instruction_counts[maxx[0]] -= 1

print(count)
