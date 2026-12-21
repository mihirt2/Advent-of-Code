from collections import deque
with open("in.txt", "r", encoding="utf-8") as file:
    lines = file.read().splitlines()
n = 2500
adj = [[] for _ in range(n)]
allcnt = set()
coords = {}
for l in lines:
    x = int(l.split('-')[0])
    for u in l[l.index('-')+1:].split(','):
        u = int(u)
        print(x,u)
        adj[x-1].append(u-1)
        adj[u-1].append(x-1)
        allcnt.add(x-1)
        allcnt.add(u-1)
n = len(allcnt)
seen = set()
q = deque()
print(n)
for a in adj:
    print(len(a))
cnt = 1
ss = 2
for u in range(n):
    if len(adj[u])==2:
        cnt += 1
        if cnt >= ss: 
            q.append((u,(0,0)))
            break
while q:
    v,point = q.popleft()
    if v in seen:
        continue
    seen.add(v)
    coords[v]=point
    if len(adj[v])==2 and point != (0,0):
        break
    for u in adj[v]:
        if len(adj[u])<=3:
            if u in seen:
                continue
            q.append((u,(point[0]+1,point[1])))
            break
print(len(seen))
print(q)
partial = set(seen)
for x in seen:
    for a in adj[x]:
        if a not in seen and len(adj[a])>=3:
            q.append((a,(coords[x][0],coords[x][1]+1)))
            partial.add(a)
while q:
    v,point = q.popleft()
    if v in seen:
        continue
    seen.add(v)
    partial.add(v)
    coords[v]=point
    for u in adj[v]:
        if len(adj[u])>=2 and u not in partial:
            q.append((u,(point[0],point[1]+1)))
            partial.add(u)
            break
q.clear()
targets = {0: (47, 30), 1: (29, 59), 2: (56, 35)}  # 0-indexed IDs for lights 1, 2, 3

transforms = [
    lambda r, c: ( r,  c), lambda r, c: ( r, -c),
    lambda r, c: (-r,  c), lambda r, c: (-r, -c),
    lambda r, c: ( c,  r), lambda r, c: ( c, -r),
    lambda r, c: (-c,  r), lambda r, c: (-c, -r),
]

for f in transforms:
    x1, y1 = f(*coords[0])
    dx, dy = targets[0][0] - x1, targets[0][1] - y1
    if all((f(*coords[k])[0] + dx, f(*coords[k])[1] + dy) == pos for k, pos in targets.items()):
        x, y = f(*coords[2025])  # light 2026 (0-indexed)
        print(f"{x + dx},{y + dy}")
        break




