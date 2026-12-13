from pathlib import Path
import numpy as np
import re
from collections import Counter
from collections import defaultdict
import heapq
def parse_line(line):
    # [int(i) for i in re.findall(r'-?\d+', line)]
    m = re.match(r'(\d+)-(\d+) (\w): (\w+)', line)
    lo, hi, char, password = m.groups()
    return int(lo), int(hi), char, password

def get_neighbors(r, c, grid,diag=False):
    ### Get valid neighbors for a cell in the grid. ###
    neighbors = []
    dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # Up, Down, Left, Right
    if diag == True:
        dirs += [(-1,-1),(1,-1), (-1,1), (1,1)]
    for dr, dc in dirs:
        nr, nc = r + dr, c + dc
        if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]):
            neighbors.append((nr, nc))
    return neighbors

#Unecessarily solve all robots at once
def solve_maze(maze):
    robots =[]
    shelters = set()
    for i in range(len(maze)):
        for j in range(len(maze[0])):
            if maze[i][j] == "@":
                robots.append((0,(i,j),set(),(i,j)))
            if maze[i][j] == "S":
                shelters.add((i,j))
    heapq.heapify(robots)
    tot_steps = 0
    while robots:
        steps, (i,j), visited,id = heapq.heappop(robots)
        visited.add((i,j))
        print(i,j)
        if (i,j) in shelters:
            print(f"robot found shelter {i,j} in {steps} steps")
            shelters.remove((i,j))
            tot_steps += steps
            tmp = []
            for rob in robots:
                if rob[-1] != id:
                    tmp.append(rob)
            robots = tmp
            heapq.heapify(robots)
            continue
        for ii, jj in get_neighbors(i,j,maze):
            if maze[ii][jj] != '#' and (ii,jj) not in visited:
                heapq.heappush(robots,(steps+1,(ii,jj),visited.copy(),id))
    print(tot_steps)
    return tot_steps


    print(robots)
with open(Path("2026") / "day10" / "day10_input.txt") as f:
# with open(Path("2026") / "day10" / "day10_test.txt") as f:
    mazes = [blob for blob in f.read().split('\n\n')]
    tot_steps = []
    for m in mazes:
        maze = [[char for char in line ] for line in m.splitlines()]
        tot_steps.append(solve_maze(maze))

print(tot_steps)
print(np.prod(tot_steps,dtype=np.longlong))