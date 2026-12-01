from pathlib import Path
import numpy as np
from collections import Counter

with open(Path("2026") / "day1" / "day1_input.txt") as f:
# with open(Path("2026") / "day1" / "day1_test.txt") as f:
    data = [int(line) for line in f.read().split('\n')]

count = Counter(data)
print(f" Part1: {np.prod([k for k,_ in count.most_common()[:3]])}")
print(f" Part2: {np.prod([k for k,_ in count.most_common()[-3:]])}")