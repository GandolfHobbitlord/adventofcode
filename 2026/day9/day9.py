from pathlib import Path
import numpy as np


with open(Path("2026") / "day9" / "day9_input.txt") as f:
# with open(Path("2026") / "day9" / "day9_test.txt") as f:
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

def part1(A):
    print(A)
    h,w = A.shape
    new_A = A.copy()
    A[:] = '.'
    while not (new_A == A).all():
        A = new_A.copy()
        for i in range(1,h-1):
            for j in range(1,w-1):
                if new_A[i,j] != ".":
                    continue
                valids = get_valids(new_A,i,j)
                if len(valids) == 1:
                    # print(f"found {valids[0]} at {i,j}")
                    new_A[i,j] = valids[0]
        # print(new_A)

    score = 0
    for i in range(1,h-1):
        for j in range(1,w-1):
            score += (i+(j-1)*1000)*score_dict[A[i,j]]
    print(score)
part1(data)