from pathlib import Path
import numpy as np
import re
from collections import defaultdict
import heapq
import numpy as np

def parse_line(line):
    nums = [int(i) for i in re.findall(r'\d+', line)]
    return nums[0], nums[1:]

def bfs(data,start,stop):
    q =[]
    visited = set()
    path = [start]
    q.append((0,start,path))
    heapq.heapify(q)
    while q:
        score, pos, path = heapq.heappop(q)
        if pos in visited:
            continue
        if pos == stop:
            return path
        visited.add(pos)
        for dst in data[pos]:
            p = path.copy()
            p.append(dst)
            s = (score+1 ,dst, p)
            heapq.heappush(q,s)

with open(Path("2026") / "day6" / "day6_input.txt") as f:
# with open(Path("2026") / "day6" / "day6_test.txt") as f:
    # data = [line for line in f.read().split('\n')]
    data = [parse_line(line) for line in f.read().split('\n')]

conn = defaultdict(set)
for src, dst in data:
    for d in dst:
        conn[src].add(d)
        conn[d].add(src)

corners = [src for src, dst in conn.items() if len(dst) == 2]

furthest_node = -1
longest = 0
# Spent way too much time overengineering a solution but this worked fine.
for node in conn.keys():
    distance = min(len(bfs(conn,node,dst)) for dst in corners)
    if distance > longest:
        longest= distance
        furthest_node = node
print(f"Answer part1: {furthest_node}")

import pydot
# Jusrt did looked at the graph manually. felt like cheating
def visualize_grid(conn):
    graph = pydot.Dot(
        graph_type="graph",
        layout="neato",
    )

    for node, neighbours in conn.items():
        if node < 4:
            color = "red"
        elif node == 2026:
            color = "green"
        else:
            color = "grey"
        graph.add_node(pydot.Node(
            node,color=color, style="filled"
        ))

        for neighbour in neighbours:
                graph.add_edge(pydot.Edge(
                    node,
                    neighbour
                ))

    graph.write_png("grid.png")
# visualize_grid(conn)

#Graphviz felt like cheating, here is a numpy solution

#Assume square
side = int(np.sqrt(len(conn)))
A = np.zeros((side,side),dtype=int)
src = corners[0]
paths = [((src,dst) , bfs(conn,src,dst)) for dst in corners[1:]]
#Find an edge
paths.sort(key= lambda x : len(x[1]))
(src,dst), path = paths[0]
A[0,:] = np.array(path)
row = 1
while row < side:
    for neighbor in conn[src]:
        if neighbor not in A:
            src = neighbor
    for neighbor in conn[dst]:
        if neighbor not in A:
            dst = neighbor
    A[row,:] = np.array(bfs(conn,src,dst))
    row+=1
print(A)