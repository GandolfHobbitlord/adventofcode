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

#line number scale
q = [(0, (-1e10, 1e10))]
count = 0
while q:
    line_nr, (lo, hi) = q.pop()
    lo, hi = sorted([lo,hi])
    if line_nr == len(data):
        print(lo,hi)
        if lo <= 2026 and hi >= 2026:
            count +=1
        continue
    if lo > hi:
        continue
    line = data[line_nr]
    # print(line)
    if len(line.split(" ")) == 5:
        exec(line.replace("acc","lo"))
        exec(line.replace("acc","hi"))
        q.append((line_nr+1,(lo,hi)))
    else:
        if_expr = "".join(line.split(' ')[-3:])
        op, val = line.split(' ')[-2:]
        val = int(val)
        # acc < 5
        ss = "".join(line.split(' ')[:5])
        if eval(if_expr.replace("acc","lo")) and eval(if_expr.replace("acc","hi")):
            #Whole interval passed
            exec(ss.replace("acc","lo"))
            exec(ss.replace("acc","hi"))
            q.append((line_nr+1,(lo,hi)))
        elif not eval(if_expr.replace("acc","lo")) and not eval(if_expr.replace("acc","hi")):
            # Do nothing
            q.append((line_nr+1,(lo,hi)))
        # logical x_or
        elif op == '<':
            new_hi = val - 1
            new_lo = val
            q.append((line_nr, (lo, new_hi)))
            q.append((line_nr, (new_lo,hi)))
            #acc > 5
        elif op == '>':
            new_lo = val + 1
            new_hi = val
            q.append((line_nr, (lo, new_hi)))
            q.append((line_nr, (new_lo,hi)))
        else:
            raise RuntimeError(f"Failed {op}")
print(count)