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

neighbors = {}

#Part 2
for x,y in edges:
    neighbors.setdefault(x, set()).add(y)
    neighbors.setdefault(y,set()).add(x)

nums = recount(edges)


num_of_prune = 1
#Part 1
while True:
    nums = recount(edges)
    has4 = {k for k, v in nums.items() if v == 4}

    if len(has4) == 1:
        break
    num_of_prune += 1
    edges = {edge for edge in edges if edge[0] in has4 and edge[1] in has4}

print(num_of_prune)
nums = recount(edges)
things = [n for n,v in nums.items() if v == 4]
print(things[0])


