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

with open(Path("2026") / "day11" / "day11_input.txt") as f:
# with open(Path("2026") / "day11" / "day11_test.txt") as f:
    data = [line for line in f.read().split('\n')]

acc = 2026
for line in data:
    if len(line.split(" ")) == 5:
        exec(line)
    else:
        s = "".join(line.split(' ')[-3:])
        if eval(s):
            ss = "".join(line.split(' ')[:5])
            exec(ss)

print(acc)