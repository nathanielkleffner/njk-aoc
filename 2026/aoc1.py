count = {}
with open(r"aoc1.txt", "r") as file:
    for line in file:
        line = line.strip()
        count[line] = count.get(line, 0) + 1

    sorted = sorted(count.items(), key=lambda x: x[1], reverse=True)
    thing = list(sorted.keys())
    #score = int(thing[0]) * int(thing[1]) * int(thing[2])
    score = int(thing[-1]) * int(thing[-2]) * int(thing[-3])
    print(score)