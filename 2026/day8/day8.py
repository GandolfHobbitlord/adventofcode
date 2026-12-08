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

# with open(Path("2026") / "day8" / "day8_input.txt") as f:
# with open(Path("2026") / "day8" / "day8_test.txt") as f:
#     data = [line for line in f.read().split('\n')]
#     data = [parse_line(line) for line in f.read().split('\n')]


def solve1(seed,pass_start,pass_length):
    start = 0
    ps = seed
    while len(ps) < pass_start+pass_length:
        ps = ps + (ps[start:start+start+1][::-1])
        start+= 1
        print(ps)
    return ps[pass_start-1:pass_start-1+pass_length]

seed = "abcde"
pass_start = 60
pass_length = 8
assert solve1(seed,pass_start,pass_length) == "dceacbed"
print(solve1("qwdbpkgr",1614,16))