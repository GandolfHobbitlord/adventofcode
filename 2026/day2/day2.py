from pathlib import Path
from collections import Counter

with open(Path("2026") / "day2" / "day2_input.txt") as f:
# with open(Path("2026") / "day2" / "day2_test.txt") as f:
    data = [line for line in f.read().split('\n')]

for p in data:
    loc = 'roygbv'
    tot_steps = 0
    for instruction in p:
        steps = loc.find(instruction)
        if steps == 0:
            steps = 6
        loc = loc[steps:] + loc[:steps]
        tot_steps += steps
    print(f"{tot_steps=}")

tot_steps = 0
for p in data:
    loc = 'roygbv'
    count = dict(Counter(p))
    while count:
        if loc[0] in count:
            print(loc[0],count[loc[0]])
            tot_steps += 6 * count[loc[0]]
            del count[loc[0]]
        else:
            targ = loc
            while targ[0] not in count:
                targ = targ[-1:] + targ[:-1]
            tot_steps += loc.index(targ[0])
            loc = targ
            count[targ[0]] -= 1
    print(tot_steps)