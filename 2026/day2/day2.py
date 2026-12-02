from pathlib import Path
from collections import Counter

with open(Path("2026") / "day2" / "day2_input.txt") as f:
# with open(Path("2026") / "day2" / "day2_test.txt") as f:
    data = [line for line in f.read().split('\n')][0]

loc = 'roygbv'
tot_steps = 0
for instruction in data:
    steps = loc.find(instruction)
    if steps == 0:
        steps = 6
    loc = loc[steps:] + loc[:steps]
    tot_steps += steps
print(f"Part 1: {tot_steps=}")

tot_steps = 0
loc = 'roygbv'
count = dict(Counter(data))
while count:
    if loc[0] in count:
        tot_steps += 6 * count[loc[0]]
        del count[loc[0]]
    else:
        targ = loc
        while targ[0] not in count:
            targ = targ[-1:] + targ[:-1]
        tot_steps += loc.index(targ[0])
        loc = targ
        count[targ[0]] -= 1
print(f"Part 2: {tot_steps=}")