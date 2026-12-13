def read_file():
    with open("input.txt", "r") as file:
        return file.read().strip().split("\n")
grid = read_file()

def part1(grid):
    count = 0
    for rij in range(len(grid)):
        for kol in range(len(grid[rij])):
            for s in range(1, len(grid)):
                if rij + s >= len(grid) or kol + s >= len(grid[rij]):
                    break
                if (grid[rij][kol] == "#" and          # linksboven
                    grid[rij][kol + s] == "#" and      # rechtsboven
                    grid[rij + s][kol] == "#" and      # linksonder
                    grid[rij + s][kol + s] == "#"):    # rechtsonder
                    count += 1
            # print(f"boom op rij {rij}, kolom {kol}")

    return count

print(part1(grid))

def is_boom(grid, r, k):           # hulpfuntie om te checken of we niet buiten de kaart gaan.
    if r < 0 or r >= len(grid) or k < 0 or k >= len(grid[0]):
        return False            # dan valt de zoektocht buiten de kaart
    return grid[r][k] == "#"    # True of False geven als er wel of niet een boom staat

print(is_boom(grid, 0, 0))
print(is_boom(grid, 0, -1))
print(is_boom(grid, 5, 0))


def part2(grid):
    count = 0
    for rij in range(len(grid)):
        for kol in range(len(grid[rij])):
            for a in range(1, len(grid)):
                for b in range(0, len(grid[rij])):
                    if rij + a >= len(grid) or kol + a >= len(grid[rij]):
                        break
                    if (is_boom(grid, rij, kol) and         # boven
                        is_boom(grid, rij + b, kol + a) and      # rechts
                        is_boom(grid, rij +b + a, kol + a - b) and      # onder
                        is_boom(grid, rij + a, kol - b)):    # links
                        count += 1
            # print(f"boom op rij {rij}, kolom {kol}")

    return count

print(part2(grid))

# print(grid)
# print(grid[0][4])
# print(grid[2][2])
# print(len(grid))
# print(len(grid[0]))
