with open("input.txt", "r") as f:
    instructions = f.read()

rainbow = "roygbv"

count = 0
idx = 0

for i in instructions:
    if idx < rainbow.index(i):
        count += rainbow.index(i) - idx
    else:
        count += 6 - idx + rainbow.index(i)

    idx = rainbow.index(i)

print(count)
