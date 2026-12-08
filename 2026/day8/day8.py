from pathlib import Path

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
# assert solve1(seed,pass_start,pass_length) == "dceacbed"

print(solve1("qwdbpkgr",1614,16))