#!/usr/bin/python3

from time import perf_counter
from functools import cache

start = perf_counter()
with open("inputs/5") as f:
    commands = tuple(f.read().rstrip("\n").split(" "))

# does command to display, returns it
@cache
def do_command(display, command):
    command = command[1:-1]
    if command == "bksp":
        new_display = display // 10
    elif command == "oct":
        new_display = int(oct(display)[2:])
    elif "->" in command:
        new_display = int(str(display).replace(command[0], command[3]))
    elif "*" in command:
        new_display = display * int(command[1:])
    elif "/" in command:
        new_display = display // int(command[1:])
    else:
        new_display = display * 10 + int(command)

    if new_display > 9999:
        return display
    return new_display

# recursively expands nodes to a given depth
# returns results as a set
@cache
def recurse(display, commands, depth):
    results = set()
    if depth == 0:
        results.add(display)
        return results
    for command in commands:
        new_display = do_command(display, command)
        results = results.union(recurse(new_display, commands, depth-1))
    return results

results = set()
for depth in range(4):
    results = results.union(recurse(0, commands, depth))
part1 = sum(results)
print(f"Part 1: {part1} ({perf_counter() - start:.4f} seconds)")

# Realized I did  the wrong solution -- could simply track new nodes and expand them.
# But since I already wrote the code for part 1, it turns out to be efficient enough
# for part 2 with memoization

result_size = len(results)
for depth in range(4, int(1e9)):
    results = results.union(recurse(0, commands, depth))
    new_result_size = len(results)
    print(f"Depth {depth} {result_size} -> {new_result_size}")
    if result_size == new_result_size:
        break
    result_size = new_result_size
part2 = sum(results)
print(f"Part 2: {part2} ({perf_counter() - start:.4f} seconds)")
