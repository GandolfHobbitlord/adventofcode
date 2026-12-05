from operator import mul, floordiv

def num(cur, op):
    return op if cur == 0 else int(str(cur) + str(op))

def arrow(cur, old, new):
    return int(str(cur).replace(str(old),str(new)))

def backspace(cur):
    return 0 if cur < 10 else int(str(cur)[:-1])

test_buttons = {
'[9]' : lambda x : num(x,9) ,
'[*9]': lambda x : mul(x,9),
'[/2]': lambda x : floordiv(x,2),
'[1->9]':  lambda x : arrow(x, 1,9),
'[oct]':  lambda x :int(oct(x)[2:]),
'[bksp]': lambda x : backspace(x)
}

real_buttons = {
"[1->9]" : lambda x : arrow(x, 1,9),
"[0->7]" : lambda x : arrow(x, 0,7),
'[bksp]': lambda x : backspace(x),
"[*6]" : lambda x : mul(x,6),
"[*9]" :  lambda x : mul(x,9),
"[9]" :  lambda x : num(x,9),
"[2]" :  lambda x : num(x,2),
"[oct]" : lambda x :int(oct(x)[2:]),
"[/3]"  :lambda x : floordiv(x,3),
}

def part1(buttons):
    visited = set()
    possibles = set()
    q = [(0,0)]
    while q:
        cur, pushes = q.pop()
        for _, button in buttons.items():
            res = button(cur)
            if pushes == 2:
                possibles.add(res)
            elif (res,pushes+1) in visited:
                continue
            else:
                visited.add(((res,pushes+1)))
                q.append(((res,pushes+1)))
    return sum(possibles)

def part2(buttons):
    visited = set()
    q = [0]
    while q:
        cur = q.pop()
        for _, button in buttons.items():
            res = button(cur)
            if res in visited or res > 9999:
                continue
            else:
                visited.add((res))
                q.append((res))
    return sum(visited)

print(f"Answer part part 1: {part1(real_buttons)}")
print(f"Answer part part 2: {part2(real_buttons)}")
