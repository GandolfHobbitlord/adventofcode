'[9] [*9] [/2] [1->9] [oct] [bksp]'
import functools

def num(cur, op):
    if cur == 0:
        return op
    else:
        return int(str(cur) + str(op))

def div(cur, op):
    return cur // op

def mult(cur, op):
    return cur*op

def arrow(cur, fro, to):
    return int(str(cur).replace(str(fro),str(to)))

# def oct(cur):
#     return oct(cur)

def backspace(cur):
    if cur < 10:
        return 0
    return int(str(cur)[:-1])


buttons = {
'[9]' : lambda x : num(x,9) ,
'[*9]': lambda x : mult(x,9),
'[/2]': lambda x : div(x,2),
'[1->9]':  lambda x : arrow(x, 1,9),
'[oct]':  lambda x :int(oct(x)[2:]),
'[bksp]': lambda x : backspace(x)
}

buttons = {
"[1->9]" : lambda x : arrow(x, 1,9),
"[0->7]" : lambda x : arrow(x, 0,7),
'[bksp]': lambda x : backspace(x),
"[*6]" : lambda x : mult(x,6),
"[*9]" :  lambda x : mult(x,9),
"[9]" :  lambda x : num(x,9),
"[2]" :  lambda x : num(x,2),
"[oct]" : lambda x :int(oct(x)[2:]),
"[/3]"  :lambda x : div(x,3),
}

visited = set()
possibles = set()
q = [(0,0)]
while q:
    cur, pushes = q.pop()
    for k, button in buttons.items():
        res = button(cur)
        if pushes == 2:
            possibles.add(res)
        elif (res,pushes+1) in visited:
            continue
        else:
            visited.add(((res,pushes+1)))
            q.append(((res,pushes+1)))
print(sum(possibles))