from collections import deque
import numpy as np
import math
with open("in.txt", "r", encoding="utf-8") as file:
    lines = file.read().splitlines()
s = lines[0]
start = 1405+10**14
lend = 16
curr = 0
currlen = len(s)
ans = [0]*lend
for i in range(lend):
    currstart = start
    while currstart > currlen:
        localind = currstart-currlen
        n=math.ceil((-1+math.sqrt(1+8*localind))/2)
        localstart = currlen+(n)*(n-1)//2+1
        offset = currstart-localstart
        currstart = (2*n-1)-offset
    ans[i] = s[currstart-1]
    start+=1

print("".join(ans))

