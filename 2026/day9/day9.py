from pathlib import Path
import numpy as np


# with open(Path("2026") / "day9" / "day9_input.txt") as f:
with open(Path("2026") / "day9" / "day9_test.txt") as f:
    data = np.array([[char for char in line ]for line in f.read().splitlines()])
data = np.pad(data,1,constant_values='#')
print(data)

trace_map = {
"F" : (False,True,True,False),
"7" : (False,False,True,True),
"L" : (True,True,False,False),
"J" : (True,False,False,True),
"-" : (False,True,False,True),
"|" : (True,False,True,False)
}

score_dict = {
    "#" : 0,
    "." : 0,
    "|" : 2 ,
    "-" : 3 ,
    "F" : 5 ,
    "7" : 7 ,
    "L" : 11,
    "J" : 13,
}

def get_valids(mat, i, j):
    #Check if we must connect something
    N = str(mat[i-1,j]) in ['7','|','F']
    E = str(mat[i,j+1]) in ['7','J','-']
    S = str(mat[i+1,j]) in ['L','|','J']
    W = str(mat[i,j-1]) in ['L','-','F']
    key = (N,E,S,W)
    valids = [k for k,v in trace_map.items() if sum(np.logical_and(np.array(key),np.array(v))) == 2]
    if len(valids) == 1:
        return valids
    #Check if we can connect something
    N = str(mat[i-1,j]) in ['.','7','|','F']
    E = str(mat[i,j+1]) in ['.','7','J','-']
    S = str(mat[i+1,j]) in ['.','L','|','J']
    W = str(mat[i,j-1]) in ['.','L','-','F']
    key = (N,E,S,W)
    valids = [k for k,v in trace_map.items() if sum(np.logical_and(np.array(key),np.array(v))) == 2]
    return valids

def fill_neccesary(A):
    print(A)
    h,w = A.shape
    new_A = A.copy()
    print(new_A.tostring())
    A[:] = '.'
    while not (new_A == A).all():
        A = new_A.copy()
        for i in range(h):
            for j in range(w):
                if new_A[i,j] != ".":
                    continue
                valids = get_valids(new_A,i,j)
                if len(valids) == 1:
                    # print(f"found {valids[0]} at {i,j}")
                    new_A[i,j] = valids[0]
        # print(new_A)
    return new_A

def score(A):
    score = 0
    h,w = A.shape
    for i in range(h):
        for j in range(w):
            score += (i+(j-1)*1000)*score_dict[A[i,j]]
    return score

def part1(data):
    return score(fill_neccesary(data))

def print_grid(A):
    for r in A:
        print("".join([c for c in r]))

def print_visited(A,visited):
    B = A.copy()
    for i,j in visited:
        B[i,j] = 'X'
    print_grid(B)

def test_for_loop(A):
    ind = np.where(A == "F")
    start = tuple([ind[0][0], ind[1][0]])
    total_nodes = np.prod(A.shape) - np.sum(A=='#')
    visited = set()
    q = [start]
    while q:
        pos = q.pop()
        if pos in visited:
            continue
        if pos == start:
            if total_nodes == len(visited):
                print("Found loop")
                print_grid(A)
                print_visited(A,visited)
                return A
        else:
            visited.add(pos)
        i,j = pos
        if N := str(A[i-1,j]) in ['7','|','F']:
            if (i-1,j) not in visited:
                q.append((i-1,j))
                continue
        if E := str(A[i,j+1]) in ['7','J','-']:
            if (i,j+1) not in visited:
                q.append((i,j+1))
                continue
        if S := str(A[i+1,j]) in ['L','|','J']:
            if (i+1,j) not in visited:
                q.append((i+1,j))
                continue
        if W := str(A[i,j-1]) in ['L','-','F']:
            if (i,j-1) not in visited:
                q.append((i,j-1))
                continue

    # print_visited(A,visited)
    if np.prod(A.shape) - np.sum(A=='#') == len(visited):
        print("Found loop")
        print_grid(A)
        print_visited(A,visited)
        return A
    else:
        # print("failed to find loop")
        # print_grid(A)
        return None

def place(A,pos):
    i = pos // A.shape[0]
    j = pos % A.shape[1]
    if pos == np.prod(A.shape):
        return test_for_loop(A)
    if A[i,j] != '.':
        return place(A, pos+1)
    else:
        for possible in get_valids(A,i,j):
            new_A = A.copy()
            new_A[i,j] = possible
            potential_A = place(new_A,pos+1)
            if potential_A is not None:
                return potential_A
        return None

def part2(data):
    A = fill_neccesary(data)
    print_grid(A)
    res = place(A,0)
    print("...............................")
    print("...............................")
    print_grid(res)
    return score(res)
    # return score(place(A,0))
print(part2(data))