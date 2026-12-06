#!/usr/bin/python3

from time import perf_counter
from collections import namedtuple

with open("inputs/3") as f:
    data = f.read().rstrip("\n").split("\n")

start = perf_counter()
part1 = part2 = 0

x_dim = len(data[0])
y_dim = len(data)

# Intially just used raw data, but throwing tree locations in a set
# and checking for locations existing in the set is much faster.
Point = namedtuple("Point", "x y")
trees = set()
for y in range(y_dim):
    for x in range(x_dim):
        if data[y][x] == '#':
            trees.add(Point(x, y))

# Part 1, just looking for regular squares
for tree in trees:
    for dim in range(1, min(x_dim - tree.x, y_dim - tree.y)):
        if (tree.x + dim, tree.y) in trees and \
           (tree.x + dim, tree.y + dim) in trees and \
           (tree.x, tree.y + dim) in trees:
               part1 += 1
print(f"Part 1: {part1} ({perf_counter() - start:.4f} seconds)")

# Part 2, look for rotated squares using x and y offsets.
# break early if rotating pushes the farthest corrner off the bottom or 
# the leftmost corner off the side
# Should realy pick pairs of trees and use those to define the squares
# for testing.  But whatever
for tree in trees:
    for x_off in range(1, x_dim - tree.x):
        for y_off in range(0, y_dim - tree.y):
            if tree.y + y_off + x_off >= y_dim or tree.x - y_off < 0:
                break
            if (tree.x + x_off, tree.y + y_off) in trees and \
               (tree.x + x_off - y_off, tree.y + y_off + x_off) in trees and \
               (tree.x - y_off, tree.y + x_off) in trees:
                   part2 += 1
print(f"Part 2: {part2} ({perf_counter() - start:.4f} seconds)")
