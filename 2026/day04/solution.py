with open("input.txt") as f:
    barcodes = f.read().splitlines()

total = 0
big = "".join(barcodes)


for barcode in barcodes:
    for L in range(1, len(barcode) + 1):
        seen = {}
        clash = False
        for p in range(len(barcode)):
            colour = barcode[p]
            if colour == "?":
                continue
            group = p % L
            if group in seen and seen[group] != colour:
                clash = True
                break
            seen[group] = colour
    
        if not clash:
            total += L
            break


answer2 = None
for L in range(1, len(big) + 1):
    seen = {}
    clash = False
    for p in range(len(big)):
        colour = big[p]
        if colour == "?":
            continue
        group = p % L
        if group in seen and seen[group] != colour:
            clash = True
            break
        seen[group] = colour

    if not clash:
        answer2 = L
        break


print("Answer 1:", total)
print("Answer 2:", answer2)