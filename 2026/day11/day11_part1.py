from pathlib import Path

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