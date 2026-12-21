from collections import deque
import numpy as np
import time
s = time.time()
with open("in.txt", "r", encoding="utf-8") as file:
    lines = file.read().splitlines()
vals = {}
loc = {}
n = 1000
adj = [[] for _ in range(n)]
q = deque()
for l in lines:
    arr = l.split()
    id1,id2,id3 = None,None,None
    a = arr[0]
    if a in vals:
        id1 = vals[a]
    else:
        vals[a] = len(vals)
        id1 = vals[a]
    if arr[2]=='at':
        x,y = arr[3].split(',')
        loc[id1]=(int(x),int(y))
        q.append(id1)
    elif arr[2]=='between':
        a = arr[3]
        b = arr[5]
        if a in vals:
            id2 = vals[a]
        else:
            vals[a]=len(vals)
            id2 = vals[a]

        if b in vals:
            id3 = vals[b]
        else:
            vals[b]=len(vals)
            id3 = vals[b]
        adj[id1].append((id2,id3))
        adj[id2].append((-1,id1,id3,-1))
        adj[id3].append((-1,id1,id2,-1))
    else:
        a = arr[4]
        if a in vals:
            id2 = vals[a]
        else:
            vals[a]=len(vals)
            id2 = vals[a]
        x,y = arr[2].split(',')
        adj[id1].append((id2,int(x),int(y)))
        adj[id2].append((id1,-int(x),-int(y)))
print(adj)
A = [[0 for _ in range(2500)] for _ in range(2500)]
bx = [0]*2500
by = [0]*2500
cnt = 0
for i in range(n):
    if i in loc:
        A[cnt][i]=1
        bx[cnt]=loc[i][0]
        by[cnt]=loc[i][1]
        cnt+=1
    for a in adj[i]:
        A[cnt][i]=-1
        if len(a)==2:
            A[cnt][a[0]]=0.5
            A[cnt][a[1]]=0.5
        elif len(a)==3:
            A[cnt][a[0]]=1
            bx[cnt]=-a[1]
            by[cnt]=-a[2]
        else:
            A[cnt][a[1]]=2
            A[cnt][a[2]]=-1
        cnt+=1
resx = np.linalg.lstsq(A,bx)[0]
resy = np.linalg.lstsq(A,by)[0]
print(f"{round(resx[vals['X']])},{round(resy[vals['X']])}")
print("Time:",time.time()-s)


