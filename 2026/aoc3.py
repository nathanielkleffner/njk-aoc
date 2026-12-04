grid = []
with open(r"aoc.txt", "r") as file:
    for line in file:
        line = line.strip()
        grid.append(list(line))

#|   # . # # #
#|   . # # . #
#|   # # . # #
#|   . # . # .
#|   . # # . #
#|  <-----len---->

length = len(grid[0])
print (f"length of grid is {length}")
squares = 0
for y in range(length):
    for x in range(length):
        if grid[y][x] == '#':
            for dx in range(1, length - x):
                if grid[y][x + dx] == '#':
                    if y+dx < length and grid[y+dx][x] == '#' and grid[y+dx][x+dx] == '#':
                        squares += 1
                        print(f"found square at {y}, {x} with size {dx}")

print(squares)