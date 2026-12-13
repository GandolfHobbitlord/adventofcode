from pathlib import Path
import numpy as np
from collections import defaultdict
import heapq

# Takes no more than 2 episode of julkalendern to run

# Todo calc shortest path to goal from each pos and use that cost if this doesn't work
def calc_cost(robots,goals):
    manhattan = []
    for robot in robots:
        manhattan.append(min(abs(robot[0]-g[0]) + abs(robot[1] -g[1]) for g in goals))
    return max(manhattan)

def move_bots(robots,maze,dir):
    new_pos = set()
    di, dj = dir
    for (i,j) in robots:
        ii = i + di
        jj = j + dj
        if maze[ii][jj] != '#':
            new_pos.add((ii,jj))
        else:
            new_pos.add((i,j))
    return new_pos

def solve_maze(maze):
    robots = set()
    shelters = set()
    best_score = defaultdict(lambda: float('inf'))
    for i in range(len(maze)):
        for j in range(len(maze[0])):
            if maze[i][j] == "@":
                robots.add((i,j))
            if maze[i][j] == "S":
                shelters.add((i,j))
    cost = calc_cost(robots,shelters)
    shelters = frozenset(shelters)
    q = [(cost, 0, frozenset(robots))]
    heapq.heapify(q)
    visited = set()
    while q:
        cost, steps, robots = heapq.heappop(q)
        visited.add((robots))
        if robots == shelters:
            return steps
        dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        for dir in dirs:
            new_robots = frozenset(move_bots(robots,maze,dir))
            man_cost = calc_cost(new_robots,shelters)
            new_cost = man_cost + steps + 1
            if best_score[new_robots] > new_cost:
                best_score[new_robots] = new_cost
                heapq.heappush(q,(new_cost, steps+1,new_robots))

with open(Path("2026") / "day10" / "day10_input.txt") as f:
# with open(Path("2026") / "day10" / "day10_test.txt") as f:
    mazes = [blob for blob in f.read().split('\n\n')]
    tot_steps = []
    for m in mazes:
        maze = [[char for char in line ] for line in m.splitlines()]
        tot_steps.append(solve_maze(maze))

print(tot_steps)
print(np.prod(tot_steps,dtype=np.longlong))