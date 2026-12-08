with open("input.txt") as f:
    grid = f.read().splitlines()

height = len(grid)       # number of rows
width = len(grid[0])     # number of columns

count1 = 0

for row in range(height):
    for col in range(width):
        if grid[row][col] == "#":
            for s in range(1, height):
                if (row + s < height and col + s < width
                        and grid[row][col + s] == "#"         # top-right
                        and grid[row + s][col] == "#"         # bottom-left
                        and grid[row + s][col + s] == "#"):   # bottom-right
                    count1 += 1

trees = set()
for row in range(len(grid)):
    for col in range(len(grid[0])):
        if grid[row][col] == "#":
            trees.add((row, col))

count2 = 0

for (row1, col1) in trees:
    for (row2, col2) in trees:
        if (row1, col1) == (row2, col2):
            continue

        dr = row2 - row1
        dc = col2 - col1

        corner3 = (row1 + dc, col1 - dr)
        corner4 = (row2 + dc, col2 - dr)

        if (corner3 in trees) and (corner4 in trees):
            count2 += 1



print(f"Part 1: {count1}")
print(f"Part 2: {count2 // 4}")