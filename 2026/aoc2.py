initial_program = []
program = []
current_state = 'r'
states = {'r': 1, 'o': 2, 'y': 3, 'g': 4, 'b': 5, 'v': 6}
acc = 0
with open(r"aoc.txt", "r") as file:
    for line in file:
        for char in line:
            if char in states:
                initial_program.append(char)

#problem 1
#program = initial_program

#problem 2
count = {'r': 0, 'o': 0, 'y': 0, 'g': 0, 'b': 0, 'v': 0}
for c in initial_program:
    count[c] = count.get(c, 0) + 1

program = ''.join('r'*count['r'])+''.join('v'*count['v'])+''.join('b'*count['b'])+''.join('g'*count['g'])+''.join('y'*count['y'])+''.join('o'*count['o'])

for c in program:
    if c in states:
        num =  states[c] - states[current_state]
        if (num <= 0):
            num += 6
        acc += num
        current_state = c


print(acc)