from pathlib import Path

with open(Path("2026") / "day3" / "day3_input.txt") as f:
# with open(Path("2026") / "day3" / "day3_test.txt") as f:
    data = [line for line in f.read().split('\n')]
# data = [parse_line(line) for line in f.read().split('\n')]

# Some spaghetti today

def part1(data):
    h = len(data)
    w = len(data[0])
    num_squares = 0
    for y in range(h):
        for x in range(w):
            if data[y][x] == '.':
                continue
            xx = x +1
            while xx < w:
                if data[y][xx] == '#':
                    if y+xx-x < h and data[y+xx-x][x] == '#' and data[y+xx-x][xx] == '#':
                     num_squares += 1
                xx += 1
    return num_squares

def is_within(data, x,xx,y,yy):
    h = len(data)
    w = len(data[0])
    if y+xx < h and x-yy < w and y+xx+yy < h and x-yy+xx < w and \
        y+xx >= 0 and x-yy >= 0 and y+xx+yy >= 0 and x-yy+xx >=0:
            return True
    return False

def part2(data):
    num_squares = 0
    h = len(data)
    w = len(data[0])
    for y in range(h):
        for x in range(w):
            if data[y][x] == '.':
                continue
            xx = x +1
            for yy in range(h-y):
                for xx in range(1,w-x):
                    if data[y+yy][x+xx] == '#':
                        if is_within(data,x,xx,y,yy):
                            if data[y+xx][x-yy] == '#' and data[y+xx+yy][x-yy+xx] == '#':
                                num_squares +=1
                                # print(f"Found square {y=} {x=} {yy=} {xx=}")
    return num_squares

print(f"Answer part 1: {part1(data)}")
print(f"Answer part 2: {part2(data)}")
