# 1. Read the input: one ID per line, as a list
with open("input.txt") as f:
    lines = f.read().splitlines()

# 2. Empty tally sheet
counts = {}

# 3. Go through every ID and tally it
for line in lines:
    if line not in counts:     # first time seeing this ID?
        counts[line] = 0       # write it on the sheet
    counts[line] += 1          # add a mark



# 4. Sort the IDs by how many marks they have, most first
top = sorted(counts, key=counts.get, reverse=True)
bottom = sorted(counts, key=counts.get, reverse=False)

# 5. Multiply the top three IDs (int() turns text into numbers)
answer = int(top[0]) * int(top[1]) * int(top[2])
answer2 = int(bottom[0]) * int(bottom[1]) * int(bottom[2])

print("Part 1:", answer)
print("Part 2:", answer2)