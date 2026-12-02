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

with open(Path("2026") / "day2" / "day2_input.txt") as f:
# with open(Path("2026") / "day2" / "day2_test.txt") as f:
    data = [line for line in f.read().split('\n')]

for p in data:
    loc = 'roygbv'
    tot_steps = 0
    for instruction in p:
        print(loc)
        steps = loc.find(instruction)
        if steps == 0:
            steps = 6
        print(instruction, steps)
        loc = loc[steps:] + loc[:steps]
        tot_steps += steps
    print(loc)
    print(f"{tot_steps=}")