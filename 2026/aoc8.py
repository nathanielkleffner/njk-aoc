import math
lines = []
with open(r"aoc.txt", "r") as file:
    for line in file:
        if line.strip():
            lines.append(line.strip())


seed = lines[0].split(":")[1].strip()
length = int(lines[2].split(":")[1])

#Part 1
# start = int(lines[1].split(":")[1])
# def make_string(password):
#     added_chars = len(password) - len(seed)
#     n = (math.isqrt(8 * added_chars + 1) - 1) // 2
#     print(f"Step n: {n}, Added: {added_chars}, Length: {len(password)}")

#     if len(password) >= (start + length):
#         return password[start - 1 : start + length - 1]

#     chars = password[n : n + n + 1]
#     new_password = password + chars[::-1]
#     return make_string(new_password)

# password = make_string(seed)
# print(password)

#Part 2
start = int(lines[1].split(":")[1]) + 100000000000000
pass_arr = []
for i in range(start-1,start+length-1):
    x = i
    while x >= len(seed):
        n = (math.isqrt(8 * (x - len(seed)) + 1) - 1) // 2
        chunk_start = len(seed) + n * (n+1) // 2
        chunk_end = chunk_start + n
        x = n + (chunk_end - x)
    pass_arr.append(x)

password = ""
for i in pass_arr:
    password += seed[i]

print(password)