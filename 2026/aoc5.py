import math
def apply_button(current, button):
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


possible_nums = {"0"}
to_visit = ["0"]

while to_visit:
    current = to_visit.pop()
    for button in instructions:
        x = apply_button(current, button)
        if len(x) <= 4 and x not in possible_nums:
            possible_nums.add(x)
            to_visit.append(x)


int_set = {int(item) for item in possible_nums}
print(sum(int_set))