from collections import Counter

NUM_TO_MULTIPLY = 3

with open("day1/input.txt") as file:
    lines = [line.strip() for line in file.readlines()]
    c = Counter(lines)
    c = c.items()
    c = list(sorted(c,key=lambda x: x[1]))
    print(c)

    res = 1
    for i in range(0, NUM_TO_MULTIPLY):
        res *= int(c[i][0])

    print(res)