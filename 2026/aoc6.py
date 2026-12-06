lines = []
with open(r"aoc.txt", "r") as file:
    for line in file:
        lines.append(line.strip())


def recount(edges):
    counts = {}
    for edge in edges:
        x,y = edge
        counts[x] = counts.get(x,0) + 1
        counts[y] = counts.get(y,0) + 1
    return counts

edges = []

for line in lines:
    first_node = line.split("-")[0]
    rest_of_nodes = line.split("-")[1].split(",")
    for node in rest_of_nodes:
        edges.append((max(int(first_node),int(node)),min(int(first_node),int(node))))

edges = set(edges)


while True:
    nums = recount(edges)
    has4 = {k for k, v in nums.items() if v == 4}

    if len(has4) == 1:
        break
        
    edges = {edge for edge in edges if edge[0] in has4 and edge[1] in has4}

nums = recount(edges)
things = [n for n,v in nums.items() if v == 4]
print(things[0])


