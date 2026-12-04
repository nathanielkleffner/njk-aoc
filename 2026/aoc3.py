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
#|   . # . . . 
#|   . . . . #
#|   . . . . . 
#|   # . . . . 
#|   . . . # . 

def get_char(x, y):
    if x < 0 or y < 0:
        raise IndexError("Index out of bounds")
    return grid[y][x]

length = len(grid[0])

# part 1


#squares = 0
#for y in range(length):
#    for x in range(length):
#        if get_char(x,y) == '#':
#            for dx in range(1, length - x):
#                if get_char(x+dx,y) == '#' and if y+dx < length and get_char[x][y+dx] == '#' and get_char[x+dx,y+dx] == '#':
#                     squares += 1
#                     rint(f"found square at {y}, {x} with size {dx}")
#return squares
    
#part 2


squares = []
seen = set()
for y in range(length):
    for x in range(length):
        if get_char(x, y) == '#':
            ass = list(range(0,length - x))
            bss = list(range(0,length - y))
            combination = [(a, b) for a in ass for b in bss]
            combination.remove((0,0))
            for a, b in combination:
                try:
                    if get_char(x+a, y+b) == '#' and get_char(x+a-b, y+b+a) == '#' and get_char(x-b, y+a) == '#':

                        square = ((x,y),(x+a,y+b),(x+a-b,y+b+a),(x-b,y+a))
                        key = frozenset(square)

                        if key not in seen:
                            seen.add(key)
                            squares.append(square)

                except IndexError:
                    continue

print(len(squares))