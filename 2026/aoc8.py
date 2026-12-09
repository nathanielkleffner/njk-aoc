lines = []
with open(r"aoc.txt", "r") as file:
    for line in file:
        if line.strip():
            lines.append(line.strip())


seed = lines[0].split(":")[1].strip()
start = int(lines[1].split(":")[1])
length = int(lines[2].split(":")[1])

print(seed, start, length)

#Part 1

def make_string(password, n):
    if len(password) >= (start + length):
        return password[start-1:start+length-1]

    chars = password[n:n+n+1]

    new_password = password + chars[::-1]
    return make_string(new_password,n+1)

password = make_string(seed, 0)
print(password)