PATH = "roygbv"

index = 0

with open("day2/input.txt") as file:
    program = file.readline()

print(program)

distance = 0
for char in program:
    index = (index + 1) % len(PATH)
    distance += 1
    while PATH[index] != char:
        index = (index + 1) % len(PATH)
        distance += 1

print(distance)