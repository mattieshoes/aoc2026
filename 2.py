#!/usr/bin/python3

from time import perf_counter
from collections import Counter

with open("inputs/2") as f:
    data = f.read().rstrip("\n")

def distance(a, b):
    nodes = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    return 6 - (nodes[a] - nodes[b]) % 6

part1 = part2 = 0
start = perf_counter()
position = 'r'
for char in data:
    part1 += distance(position, char)
    position = char
print(f"Part 1: {part1} ({perf_counter() - start:.4f} seconds)")

counts = Counter(data)
position = 'r'
while len(counts) > 0:
    max_item = ''
    max_dist = 0
    for item, count in counts.items():
        if distance(position, item) > max_dist:
            max_dist = distance(position, item)
            max_item = item
    part2 += max_dist + 6 * (counts[max_item] - 1)
    position = max_item
    del counts[max_item]
print(f"Part 2: {part2} ({perf_counter() - start:.4f} seconds)")
