barcodes = []
possible_characters = ['r','o','y','g','b','v']

with open(r"aoc.txt", "r") as file:
    for line in file:
        line = line.strip()
        barcodes.append(line)

barcode = "".join(barcodes)
print(barcodes)
sum = 0

for barcode in barcodes:
    for k in range(1,len(barcode)+1):
        buckets: dict[int, list[str]] = {}
        for i in range(len(barcode)):
            mod = i % k
            if mod not in buckets:
                buckets[mod] = [barcode[i]]
            else:
                buckets[mod].append(barcode[i])

        #   o  ?  ?  v  ?  ?  ?  y
        valid = True
        for bucket in buckets.values():
            known_colors = [c for c in bucket if c != '?']
            if len(set(known_colors)) > 1:
                valid = False
                break

        if valid:
            sum += k
            break

        
print(sum)