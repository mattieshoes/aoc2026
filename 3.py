#!/usr/bin/python3

from time import perf_counter

with open("inputs/3") as f:
    data = f.read().rstrip("\n").split("\n")

start = perf_counter()
part1 = part2 = 0

x_dim = len(data[0])
y_dim = len(data)

# just looks for squares of all valid dimensions from each starting point
for x in range(x_dim):
    for y in range(y_dim):
        if data[x][y] != '#':
            continue
        for dim in range(1, min(x_dim - x, y_dim - y)):
                if data[x+dim][y] == '#' and data[x][y+dim] == '#' and data[x+dim][y+dim] == '#':
                    part1 += 1

print(f"Part 1: {part1} ({perf_counter() - start:.4f} seconds)")

# define bounding square, then use an offset to slide the corners of internal rotated square clockwise
# along the bounding square's perimeter
for x in range(x_dim):
    for y in range(y_dim):
        for dim in range(1, min(x_dim - x, y_dim - y)):
            for offset in range(0, dim):
                corners = [(x+offset, y), (x+dim, y+offset), (x+dim-offset, y+dim), (x, y+dim-offset)]
                if data[corners[0][0]][corners[0][1]] == '#' and \
                   data[corners[1][0]][corners[1][1]] == '#' and \
                   data[corners[2][0]][corners[2][1]] == '#' and \
                   data[corners[3][0]][corners[3][1]] == '#':
                       part2 += 1

print(f"Part 2: {part2} ({perf_counter() - start:.4f} seconds)")
