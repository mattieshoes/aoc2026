#!/usr/bin/python3

from time import perf_counter

# Picks a segment size to be repeated
# Throws values that align into a set for that position in the repeating sequence
# if we get two different values, it can't repeat with this segment size
# iterate through all segment sizes shorter than the full barcode length

def solve(barcode):
    for segment_size in range(1, len(barcode)):
        sets = [set() for _ in range(segment_size)]
        index = 0
        found = True
        for c in barcode:
            if c != '?':
                sets[index].add(c)
                if len(sets[index]) > 1:
                    found = False
                    break
            index = (index + 1) % segment_size
        if found:
            return segment_size
    return len(barcode)

start = perf_counter()
with open("inputs/4") as f:
    lines = f.read().rstrip("\n").split("\n")
part1 = part2 = 0

# Part 1
for line in lines:
    part1 += solve(line)
print(f"Part 1: {part1} ({perf_counter() - start:.4f} seconds)")

# Part 2
part2 = solve(''.join(lines))
print(f"Part 2: {part2} ({perf_counter() - start:.4f} seconds)")
