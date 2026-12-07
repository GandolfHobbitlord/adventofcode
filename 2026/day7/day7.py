from pathlib import Path
import z3

with open(Path("2026") / "day7" / "day7_input.txt") as f:
# with open(Path("2026") / "day7" / "day7_test.txt") as f:
    data = [line for line in f.read().split('\n')]
    solver = z3.Solver()
    dir_names = ["_x", "_y"]
    for line in data:
        match line.split(" "): # match statements are a new discovery this year, no more regexps?
            case [a, "is", "between", b, "and", c]:
                for dir_name in dir_names:
                    solver.add(z3.Real(a+dir_name) == (z3.Real(b+dir_name) + z3.Real(c+dir_name)) / 2)
            case [a, "is", "at", b]:
                cords = [int(c) for c in b.split(',')]
                for cord, dir_name in zip(cords, dir_names):
                       solver.add(z3.Real(a+dir_name) == cord)
            case [a, 'is', b, 'from', c]:
                cords = [int(c) for c in b.split(',')]
                for cord, dir_name in zip(cords, dir_names):
                    solver.add(z3.Real(a+dir_name) == z3.Real(c+dir_name) + cord)
            case _:
                raise ValueError("Parser error")

assert solver.check() == z3.sat
m = solver.model()

print(f"Part 1: {m[z3.Real('SHOVEL_x')]},{m[z3.Real('SHOVEL_y')]}")
print(f"Part 2: {m[z3.Real('X_x')]},{m[z3.Real('X_y')]}")
