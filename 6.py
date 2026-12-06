#!/usr/bin/python3

from time import perf_counter
from collections import namedtuple

Point = namedtuple("Point", ["x", "y"])

# returns a set of neighboring nodes on the grid
# discards out-of-bounds nodes
def get_neighbors(pt, dimension):
    directions = {Point(pt.x-1, pt.y), Point(pt.x+1, pt.y), \
           Point(pt.x, pt.y-1), Point(pt.x, pt.y+1)}
    for d in list(directions):
        if d.x < 0 or d.y < 0 or d.x >= dimension or d.y >= dimension:
            directions.remove(d)
    return directions

# constructs a grid of all the points
def construct_grid(lights, dimension):
    edges = [0, dimension-1]
    solved = set()
    frontier = set()
    grid = {}
    
    # find corner and arbitrarily make it  (0,0)
    for key, value in lights.items():
        if len(value) == 2:
            corner = key
            break
    grid[corner] = Point(0, 0)
    grid[Point(0, 0)] = corner
    solved.add(corner)

    # make the connecting sides arbitrarily (0,1) and (1,0)
    c = list(lights[corner])
    grid[c[0]] = Point(0, 1)
    grid[Point(0, 1)] = c[0]
    grid[c[1]] = Point(1, 0)
    grid[Point(1, 0)] = c[1]
    frontier.update(c)

    # iterate through frontier nodes (ie. placed but with unplaced connections)
    # solve any with only one unplaced connection
    # special code for solving edges, which we can detect by how many neighbors
    while len(frontier) > 0:
        # iterate through frontier nodes
        for val in list(frontier):
            location = grid[val]
            connections = lights[val].copy()
            neighbors = get_neighbors(location, dimension)

            # remove directions and connections that are already known
            for c in list(connections):
                if c in solved or c in frontier:
                    connections.remove(c)
                    neighbors.remove(grid[c])

            # If there's only one neighbor and one connection, add it
            if len(connections) == 1: 
                c = connections.pop()
                n = neighbors.pop()
                grid[c] = n
                grid[n] = c
                frontier.add(c)
                solved.add(val)
                frontier.remove(val)
            # or if it's a side piece with two connections, we can solve the edge
            elif len(connections) == 2 and len(lights[val]) == 3:
                for n in list(neighbors):
                    if n.x not in edges and n.y not in edges:
                        neighbors.remove(n)
                for c in list(connections):
                    if len(lights[c]) == 4:
                        connections.remove(c)
                if len(connections) == 1: 
                    c = connections.pop()
                    n = neighbors.pop()
                    grid[c] = n
                    grid[n] = c
                    frontier.add(c)
            elif len(connections) == 0: # piece is already solved
                frontier.remove(val)
                solved.add(val)
    return grid

start = perf_counter()
# parse input into a hash id -> set()
# fill in the missing values so we have a complete map
# of connections to each light
with open("inputs/6") as f:
    lines = f.read().rstrip("\n").split("\n")
lights = {}
for line in lines:
    fields = line.split("-")
    light = int(fields[0])
    connections = [int(n) for n in fields[1].split(",")]
    if light not in lights:
        lights[light] = set()
    for c in connections:
        if c not in lights:
            lights[c] = set()
        lights[light].add(c)
        lights[c].add(light)
dimension = int(len(lights) ** 0.5)
    
part1 = part2 = 0

grid = construct_grid(lights, dimension)
center = dimension//2
part1 = grid[Point(center, center)]

print(f"Part 1: {part1} ({perf_counter() - start:.4f} seconds)")

# flips the grid in various ways
# x - horizontal flip
# y - vertical flip
# i - invert (swaps x and y coordinates)
def flip(grid, dimension, modes):
    maxval = dimension - 1
    newgrid = {}
    for key, val in grid.items():
        if isinstance(key, int):
            if modes[0] == "x":
                newgrid[key] = Point(maxval-val.x, val.y)
                newgrid[Point(maxval-val.x, val.y)] = key
            elif modes[0] == "y":
                newgrid[key] = Point(val.x, maxval-val.y)
                newgrid[Point(val.x, maxval-val.y)] = key
            elif modes[0] == "i": 
                newgrid[key] = Point(val.y, val.x)
                newgrid[Point(val.y, val.x)] = key

    if len(modes) == 1:
        return newgrid
    else:
        return flip(newgrid, dimension, modes[1:])

# there are 8 possible orientations of our grid
# just generate all of them
# original, flip x axis, flip y axis, flip both
# invert (swap x/y), flip x, flip y, flip both
grids = [grid]
grids.append(flip(grid, dimension, ["x"]))
grids.append(flip(grid, dimension, ["y"]))
grids.append(flip(grid, dimension, ["x", "y"]))
grids.append(flip(grid, dimension, ["i"]))
grids.append(flip(grid, dimension, ["i", "x"]))
grids.append(flip(grid, dimension, ["i", "y"]))
grids.append(flip(grid, dimension, ["i", "x", "y"]))

# find the distance between 3 and 1 given
# no need for the other two distances
target_distance = Point(56-47, 35-30)

# find the grid that has matching distance
for g in grids:
    distance = Point(g[3].x - g[1].x, g[3].y - g[1].y)
    # calculate the offset (ie. grid doesn't start at (0,0))
    if distance == target_distance:
         offset = Point(56-g[3].x, 35-g[3].y)
         part2 = Point(g[2026].x+offset.x, g[2026].y+offset.y)
         break
print(f"Part 2: {part2} ({perf_counter() - start:.4f} seconds)")
