

with open("day3/input.txt") as file:
    grid = [line.strip() for line in file.readlines()]

for i in range(len(grid)):
    for j in range(len(grid[0])):
        start = [i,j]
        while i < len(grid) and j <len(grid[0]):
            