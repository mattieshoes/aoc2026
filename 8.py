#!/usr/bin/python3

from time import perf_counter

start = perf_counter()
with open("inputs/8") as f:
    lines = [x.split(": ") for x in f.read().rstrip("\n").split("\n")]
part1 = part2 = 0
seed, pw_start, pw_length = lines[0][1], int(lines[1][1]), int(lines[2][1])

# naive approach, expand string in memory until it's past the end of the password, then extract it
def get_password(seed, pw_start, pw_length):
    pw_end = pw_start + pw_length

    seed += seed[0]
    n = 1 
    while pw_end > len(seed):
        seed = seed + seed[n*2:n-1:-1]
        n += 1

    # - 1 because stupid 1 based indexing
    return seed[pw_start - 1:pw_start + pw_length - 1]
    
part1 = get_password(seed, pw_start, pw_length)
print(f"Part 1: {part1} ({perf_counter() - start:.4f} seconds)")

# returns the letter at a given position without expanding the string
def get_letter_by_index(seed, index):
    if(index <= len(seed)):
        return seed[index-1]

    # there has to be some better way to do this
    length = len(seed)
    n = 1
    while index > length + n:
        length += n
        n += 1

    offset = index - length - 1
    previous = n * 2 - 1 - offset

    return get_letter_by_index(seed, previous)

# returns teh whole password by iterating over the indices
def get_password_by_index(seed, pw_start, pw_length):
    pw = ''
    for i in range(pw_start, pw_start + pw_length):
        pw += get_letter_by_index(seed, i)
    return pw

# part2 = get_password_by_index(seed, pw_start, pw_length)
part2 = get_password_by_index(seed, pw_start + 100000000000000, pw_length)
print(f"Part 2: {part2} ({perf_counter() - start:.4f} seconds)")
