#!/usr/bin/python3

from time import perf_counter
from collections import namedtuple
import re

start = perf_counter()
with open("inputs/7") as f:
    lines = f.read().rstrip("\n").split("\n")
part1 = part2 = 0

Point = namedtuple("Point", ["x", "y"])
locations = {}
uncompleted = set(lines)

unsolved = 999999
while len(uncompleted) < unsolved:
    unsolved = len(uncompleted)
    print(len(uncompleted))
    for instruction in uncompleted.copy():
        if "is at" in instruction:
            m = re.search(r"(.+) is at (.+),(.+)", instruction)
            locations[m.group(1)] = Point(int(m.group(2)), int(m.group(3)))
            uncompleted.remove(instruction)
        elif "from" in instruction:
            m = re.search(r"(.+) is (.+),(.+) from (.+)", instruction)
            if m.group(4) in locations and m.group(1) not in locations:
                loc = locations[m.group(4)]
                locations[m.group(1)] = Point(loc.x + int(m.group(2)), loc.y + int(m.group(3)))
                uncompleted.remove(instruction)
            elif m.group(1) in locations and m.group(4) not in locations:
                loc = locations[m.group(1)]
                locations[m.group(4)] = Point(loc.x - int(m.group(2)), loc.y - int(m.group(3)))
                uncompleted.remove(instruction)
        elif "between" in instruction:
            m = re.search(r"(.+) is between (.+) and (.+)", instruction)
            if m.group(2) in locations and m.group(3) in locations:
                loc1 = locations[m.group(2)]
                loc2 = locations[m.group(3)]
                locations[m.group(1)] = Point((loc1.x + loc2.x) // 2, (loc1.y + loc2.y) // 2)
                uncompleted.remove(instruction)
            elif m.group(1) in locations and m.group(2) in locations:
                loc1 = locations[m.group(1)]
                loc2 = locations[m.group(2)]
                offset = Point(loc1.x - loc2.x, loc1.y-loc2.y)
                locations[m.group(3)] = Point(loc1.x + offset.x, loc1.y + offset.y)
                uncompleted.remove(instruction)
            elif m.group(1) in locations and m.group(3) in locations:
                loc1 = locations[m.group(1)]
                loc2 = locations[m.group(3)]
                offset = Point(loc1.x - loc2.x, loc1.y-loc2.y)
                locations[m.group(3)] = Point(loc1.x + offset.x, loc1.y + offset.y)
                uncompleted.remove(instruction)

part1 = locations["SHOVEL"]
print(f"Part 1: {part1} ({perf_counter() - start:.4f} seconds)")


#part2 = locations["X"]
print(f"Part 2: {part2} ({perf_counter() - start:.4f} seconds)")
