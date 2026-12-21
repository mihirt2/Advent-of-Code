from collections import deque
import numpy as np
import heapq
import math
with open("in.txt", "r", encoding="utf-8") as file:
    arr = file.read().splitlines()
current_intervals = [(2026,2026)]
new_intervals = []
INF = 10**18
cnt = 0
for a in arr[::-1]:
    for (lo,hi) in current_intervals:
        x = a.split()
        if x[3]=='+' and x[2]=='acc': 
            new_intervals.append((lo-int(x[4]),hi-int(x[4])))
        elif x[3]=='+' and x[4]=='acc': 
            new_intervals.append((lo-int(x[2]),hi-int(x[2])))
        elif x[3]=='-' and x[2]=="acc": 
            new_intervals.append((lo+int(x[4]),hi+int(x[4])))
        else: 
            new_intervals.append((int(x[2])-hi,int(x[2])-lo))
        if len(x) > 5:
            last_int = new_intervals.pop()
            cutoff = int(x[8])
            if x[7]=='<':
                cond_int = (-INF,cutoff-1)
                inv_cond_int = (cutoff,INF)
            else:
                cond_int = (cutoff+1,INF)
                inv_cond_int = (-INF,cutoff)
            int1 = (max(last_int[0],cond_int[0]),min(last_int[1],cond_int[1]))
            int2 = (max(lo,inv_cond_int[0]),min(hi,inv_cond_int[1]))
            if int1[1] >= int1[0]:
                new_intervals.append(int1)
            if int2[1] >= int2[0]:
                new_intervals.append(int2)

    new_intervals.sort()
    prevlo = new_intervals[0][0]
    currhi = new_intervals[0][1]
    current_intervals.clear()
    for (lo,hi) in new_intervals[1:]:
        if hi < lo: continue
        if lo <= currhi+1:
            currhi = max(currhi,hi)
        else:
            current_intervals.append((prevlo,currhi))
            prevlo = lo
            currhi = hi
    current_intervals.append((prevlo,currhi)) # last one    
    cnt+=1
    new_intervals.clear()
    print(len(current_intervals))
ans = 0
for (lo,hi) in current_intervals:
    ans += (hi-lo+1)
print(ans)