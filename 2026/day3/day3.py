from pathlib import Path
import numpy as np
import re
from collections import Counter
from collections import defaultdict

def parse_line(line):
    # [int(i) for i in re.findall(r'-?\d+', line)]
    m = re.match(r'(\d+)-(\d+) (\w): (\w+)', line)
    lo, hi, char, password = m.groups()
    return int(lo), int(hi), char, password

with open(Path("2026") / "day3" / "day3_input.txt") as f:
# with open(Path("2026") / "day3" / "day3_test.txt") as f:
    data = [line for line in f.read().split('\n')]
# data = [parse_line(line) for line in f.read().split('\n')]
h = len(data)
w = len(data[0])
square = 0
# for y in range(h):
#     for x in range(w):
#         if data[y][x] == '.':
#             continue
#         xx = x +1
#         while xx < w:
#             if data[y][xx] == '#':
#                 if y+xx-x < h and data[y+xx-x][x] == '#' and data[y+xx-x][xx] == '#':
#                  square += 1
#             xx += 1
# print(square)
def is_within(data, x,i,y,j):
    if y+xx < h and x-yy < w and y+xx+yy < h and x-yy+xx < w:
        if y+xx >= 0 and x-yy >= 0 and y+xx+yy >= 0 and x-yy+xx >=0:
            return True
    return False

for y in range(h):
    for x in range(w):
        if data[y][x] == '.':
            continue
        xx = x +1
        for yy in range(h-y):
            for xx in range(1,w-x):
                if data[y+yy][x+xx] == '#':
                    if is_within(data,x,xx,y,yy):
                        if data[y+xx][x-yy] == '#' and data[y+xx+yy][x-yy+xx] == '#':
                            square +=1
                            print(f"Found square {y=} {x=} {yy=} {xx=}")
print(square)