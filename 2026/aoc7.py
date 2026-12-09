lines = []
with open(r"aoc.txt", "r") as file:
    for line in file:
        if line.strip():
            lines.append(line.strip())

at = {}
_from = {}
between = {}
where_to_go = {}

for line in lines:
    x = line.split(' ')
    if x[2] == 'at':
        lat, lon = map(int, x[3].split(','))
        at[x[0]] = (lat, lon)
        where_to_go[x[0]] = 'at'
    elif x[-2] == 'from':
        i, j = map(int, x[2].split(','))
        _from[x[0]] = [x[-1], i, j]
        where_to_go[x[0]] = 'from'
    else:
        between[x[0]] = [x[-1], x[-3]]
        where_to_go[x[0]] = 'between'

#part 1

def apply(loc, x, y):
    return (loc[0] + x, loc[1] + y)

def get_between(loc1, loc2):
    return ((loc1[0] + loc2[0]) / 2, (loc1[1] + loc2[1]) / 2)

def find(start):
    where = where_to_go[start]
    if where == 'at':
        return at[start]
    if where == 'from':
        place, x, y = _from[start]
        return apply(find(place), x, y)
    if where == 'between':
        a, b = between[start]
        return get_between(find(a), find(b))
result = find('X')
print(f"{int(result[0])},{int(result[1])}")
