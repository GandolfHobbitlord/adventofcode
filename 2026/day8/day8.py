import numpy as np

def solve1(seed,pass_start,pass_length):
    start = 0
    ps = seed
    while  pass_start+pass_length > start + len(ps):
        ps = ps[1:] + (ps[:start+1][::-1])
        start += 1
        print(start, len(ps))
    return ps[pass_start-start-1:pass_start-1-start+pass_length]

seed = "abcde"
pass_start = 60
pass_length = 8
assert solve1(seed,pass_start,pass_length) == "dceacbed"

def find_root(a,b,c):
        x1 = (-b+np.sqrt((b**2)-(4*(a*c))))/(2*a)
        return int(x1)

def find_n(index):
    return find_root(0.5,0.5,-index+1) + 1


def get_character(seed,index): #So many off by one errors, suprised it works
    i = index
    while True:
        if i <= len(seed):
            return seed[i-1]
        i = i - len(seed)
        n = find_n(i)
        lower = n*(n+1)//2
        offset = lower-i
        i = n + offset


print(get_character("abcde",8))
print("".join(get_character("abcde", i) for i in range(60,60+8)))
print("".join(get_character("qwdbpkgr", i) for i in range(1614,1614+16)))
print("".join(get_character("qwdbpkgr", i) for i in range(1614+100000000000000,1614+100000000000000+16)))
