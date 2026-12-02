#!/usr/bin/python3

from time import perf_counter
from collections import Counter

def distance(a, b):
    nodes = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    return 6 - (nodes[a] - nodes[b]) % 6

with open("inputs/2") as f:
    data = f.read().rstrip("\n")

part1 = part2 = 0
start = perf_counter()
position = 'r'
for char in data:
    part1 += distance(position, char)
    position = char
print(f"Part 1: {part1} ({perf_counter() - start:.4f} seconds)")

counts = dict(Counter(data))
position = 'r'
while(True):
    max = ''
    max_dist = 0
    for n in counts.keys():
        if counts[n] > 0:
            if distance(position, n) > max_dist:
                max_val = n
                max_dist = distance(position, n)
    if max_dist == 0:
        break
    part2 += max_dist + 6 * (counts[max_val] - 1)
    position = max_val
    counts[max_val] = 0

print(f"Part 2: {part2} ({perf_counter() - start:.4f} seconds)")
