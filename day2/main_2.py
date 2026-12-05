from collections import Counter
PATH = "roygbv"

index = 0

with open("day2/input.txt") as file:
    program = file.readline()

c = Counter(program)
print(c)
program = ['r'] * c['r']
program.extend(['v'] * c['v'])
program.extend(['b'] * c['b'])
program.extend(['g'] * c['g'])
program.extend(['y'] * c['y'])
program.extend(['o'] * c['o'])
print(program)


distance = 0
for char in program:
    index = (index + 1) % len(PATH)
    distance += 1
    while PATH[index] != char:
        index = (index + 1) % len(PATH)
        distance += 1

print(distance)