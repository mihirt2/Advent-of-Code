from collections import deque
import numpy as np
import heapq
import math
with open("in.txt", "r", encoding="utf-8") as file:
    arr = file.read().splitlines()

# answers: 533, 72 , 33, 34 25?
print(533*72*33*34*25)
q = deque()
ans = 1
ind = 0
n = len(arr)



for ff in range(1):
    currans= 0
    rob = (-1,-1)
    targets = []
    state = []
    robots = []
    heap = []
    targetmap = {}
    tempq = deque()
    while ind < n and arr[ind] != "":
        for j in range(len(arr[ind])):
            if arr[ind][j]=='@':
                robots.append((ind,j))
            elif arr[ind][j]=='S':
                tempq.append((len(targets),(ind,j),0))
                targets.append((ind,j))
        ind+=1
    heapq.heappush(heap,(0,0,robots)) # (total hueristic cost, -cost so far, state)
    seen = set()
    m = len(arr[ind-1])
    dist = {}    
    currseen = set() 
    k = len(robots)
    target_distances = [{} for _ in range(k)]
    while tempq:
        id,curr,x = tempq.popleft()
        if curr in seen:
            continue
        if arr[curr[0]][curr[1]]=='#': continue
        target_distances[id][curr]=x
        seen.add(curr)
        for dx,dy in [(-1,0),(0,-1),(0,1),(1,0)]:
            tempq.append((id,(curr[0]+dx,curr[1]+dy),x+1))
    while heap:
        _,x,currpos = heapq.heappop(heap)
        x*=-1
        if tuple([t for t in targets]) in dist: break
        if tuple(currpos) in seen:
            continue
        dist[tuple(currpos)]=x
        seen.add(tuple(currpos))
        for dx,dy in [(-1,0),(0,-1),(0,1),(1,0)]:
            newpos = []
            currdist = 0
            for i,r in enumerate(currpos):
                currnew = (r[0]+dx,r[1]+dy)
                if arr[currnew[0]][currnew[1]]=='#':
                    currnew = r
                currdist = max(currdist,target_distances[i][currnew])
                newpos.append(currnew)
            heapq.heappush(heap,(currdist+x+1,-(x+1),(newpos)))
    ansmy = []

    print(dist[tuple([t for t in targets])])
    for x,y in targets:
        ansmy.append((x,y))
    ans *= dist[tuple(ansmy)]
    ind+=1
    print(ans)
print(ans)    
        
    


