with open("input.txt") as f:
    program = f.read().strip()

colors = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


current_position = 0
total1 = 0

for color in program:
    target_position = colors[color]
    distance = (target_position - current_position) % 6
    if distance == 0:
        distance = 6
    total1 += distance
    current_position = target_position


counts = {}
for color in colors:
    counts[color] = program.count(color)

current_position = 0
total2 = 0

for _ in range(len(program)):
    best_color = None
    best_distance = 0

    for color in counts:
        if counts[color] > 0:
            d = (colors[color] - current_position) % 6
            if d == 0:
                d = 6
            if d > best_distance:
                best_distance = d
                best_color = color

    total2 += best_distance
    counts[best_color] -= 1
    current_position = colors[best_color]


print("Part 1:", total1)
print("Part 2:", total2)