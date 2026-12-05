import math
def apply_button(current, button):
    print(button)
    button = button[1:-1]
    if len(button) == 1:
        if current == "0":
            return button
        else:
            current += button
            return current
    if button == "oct":
        return f"{int(current):o}"
    if button == "bksp":
        if len(current) == 1:
            return "0"
        else:
            return current[:-1]
    if button[0] == "*":
        return str(int(current) * int(button[1]))
    if button[0] == "/":
        if current == "0":
            return "0"
        else:
            return str(math.floor(int(current) / int(button[1])))
    if button[2] == ">":
        replaced = current.replace(button[0], button[3])
        return replaced

instructions = []
with open(r"aoc.txt", "r") as file:
    for line in file:
        instructions = line.split(' ')


one_instruction = [[item] for item in instructions]
two_instruction = []
for i in range(len(instructions)):
    for j in range(len(instructions)):
        x = [instructions[i],instructions[j]]
        two_instruction.append(x)

three_instruction = []
for i in range(len(instructions)):
    for j in range(len(instructions)):
        for k in range(len(instructions)):
            x = [instructions[i],instructions[j],instructions[k]]
            three_instruction.append(x)


instructions = one_instruction + two_instruction + three_instruction
for i in instructions:
    print(i)

possible_nums = set()
for sets in instructions:
    num = "0"
    for button in sets:
        num = apply_button(num, button)
    possible_nums.add(num)

int_set = {int(item) for item in possible_nums}
print(sum(int_set))