count = {}

with open(r"aoc1.txt", "r") as file:
    for line in file:
        line = line.strip()
        count[line] = count.get(line, 0) + 1

sorted = sorted(count.items(), key=lambda x: x[1], reverse=True)

#problem 1
#score = int(sorted[0][0]) * int(sorted[1][0]) * int(sorted[2][0])

#problem 2
score = int(sorted[-1][0]) * int(sorted[-2][0]) * int(sorted[-3][0])

print(score)