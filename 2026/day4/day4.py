from pathlib import Path

with open(Path("2026") / "day4" / "day4_input.txt") as f:
# with open(Path("2026") / "day4" / "day4_test.txt") as f:
    data = [line for line in f.read().split('\n')]
    # data = [parse_line(line) for line in f.read().split('\n')]

def startswith(snippet, checker):
    new_snippet = str()
    for s,c in zip(snippet,checker):
        if c == '?':
            new_snippet += s
        elif s == '?':
            new_snippet += c
        elif s == c:
            new_snippet += s
        else:
            return False, snippet
    if len(snippet) > len(new_snippet):
        new_snippet = snippet # not really needed but added for completness
    return True, new_snippet

def solve(data,part2):
    if part2:
        data = [''.join(data)]
    tot_cost = 0
    for line in data:
        i = 0
        found_cost = False
        while not found_cost:
            i += 1
            snippet = line[:i]
            checker = line
            while True:
                    equal, snippet = startswith(snippet,checker)
                    if equal:
                        if len(snippet) < len(checker):
                            checker = checker[len(snippet):]
                        else:
                            tot_cost += i
                            found_cost = True
                            break
                    else:
                        break
    return tot_cost

print(f"Answer part 1 {solve(data.copy(),part2=False)}")
print(f"Answer part 2 {solve(data.copy(),part2=True)}")





