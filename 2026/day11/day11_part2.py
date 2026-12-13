from pathlib import Path
import functools
import operator

with open(Path("2026") / "day11" / "day11_input.txt") as f:
# with open(Path("2026") / "day11" / "day11_test.txt") as f:
    data = [line for line in f.read().split('\n')]

ops = {
    "+" :operator.add,
    '-' : operator.sub
}

#Used exec from the start but apparently exec doesn't work well with cache/recursion
def execute(line, acc):
    match line.split(" "):
        case ["acc", "=", val, op, "acc"]:
            return ops[op](int(val),acc)
        case ["acc", "=", "acc", op, val]:
            return ops[op](acc,int(val))
        case _:
            raise ValueError(f"Unknown expression: {line.split(' ')}")

@functools.cache
def solve2(q):
    line_nr, (lo, hi) = q
    lo, hi = sorted([lo,hi])
    if line_nr == len(data):
        if lo <= 2026 <= hi:
            return 1
        return 0
    line = data[line_nr]
    if len(line.split(" ")) == 5:
        lo = execute(line,lo)
        hi = execute(line,hi)
        return solve2((line_nr+1,(lo,hi)))
    else:
        if_expr = "".join(line.split(' ')[-3:])
        op, val = line.split(' ')[-2:]
        val = int(val)
        expression = " ".join(line.split(' ')[:5])
        if eval(if_expr.replace("acc","lo")) and eval(if_expr.replace("acc","hi")):
            #Whole interval passed
            lo = execute(expression,lo)
            hi = execute(expression,hi)
            return solve2((line_nr+1,(lo,hi)))
        elif not eval(if_expr.replace("acc","lo")) and not eval(if_expr.replace("acc","hi")):
            # Do nothing
            return solve2((line_nr+1,(lo,hi)))

        elif op == '<':
            new_hi = val - 1
            new_lo = val
            res = 0
            res += solve2((line_nr, (lo, new_hi)))
            res += solve2((line_nr, (new_lo,hi)))
            return res
            #acc > 5
        elif op == '>':
            new_lo = val + 1
            new_hi = val
            res = 0
            res += solve2((line_nr, (lo, new_hi)))
            res += solve2((line_nr, (new_lo,hi)))
            return res
        else:
            raise RuntimeError(f"Failed {op}")

start = (0, (-float('inf'), float('inf')))
print(solve2(start))
