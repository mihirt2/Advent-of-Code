from collections import deque
import numpy as np
import math
from ortools.sat.python import cp_model

with open("in.txt", "r", encoding="utf-8") as file:
    lines = file.read().splitlines()
for i,l in enumerate(lines):
    lines[i] = list(lines[i])
n = len(lines)
m = len(lines[0])
times = {'|':2,'-':3,'F':5,'7':7,'L':11,'J':13,'.':0,'#':0}
lines[0][0]='F'
lines[0][-1]='7'
lines[-1][0]='L'
lines[-1][-1]='J'
print(n,m)
ds = [(1,0),(-1,0),(0,-1),(0,1)]
for run in range(100):
    for i in range(n):
        for j in range(m):
            if lines[i][j] != '.': continue
            ok = [1,1,1,1] # down up left right
            superok = [0,0,0,0]
            curr = 0
            for dx,dy in ds:
                newi = i+dx
                newj = j+dy
                if newi < 0 or newi >= n or newj < 0 or newj >= m:
                    ok[curr]=0
                    curr+=1
                    continue
                if lines[newi][newj]=='#':
                    ok[curr]=0
                    curr+=1
                    continue
                # check allignment
                match lines[newi][newj]:
                    case '|':
                        if dy != 0: ok[curr]=0
                        else: superok[curr]=1
                    case '-':
                        if dx != 0: ok[curr]=0
                        else: superok[curr]=1
                    case 'F': 
                        if (dx == 1 and dy == 0) or (dx == 0 and dy == 1): 
                            ok[curr]=0
                        else:
                            superok[curr]=1
                    case '7':
                        if (dx == 1 and dy == 0) or (dx == 0 and dy == -1): ok[curr]=0
                        else: superok[curr]=1
                    case 'L':
                        if (dx == -1 and dy == 0) or (dx == 0 and dy == 1): ok[curr]=0
                        else: superok[curr]=1
                    case 'J':
                        if (dx == -1 and dy == 0) or (dx == 0 and dy == -1): ok[curr]=0
                        else: superok[curr]=1
                curr+=1
            if sum(superok)==2:
                ok = superok
            if sum(ok)==2:
                if ok[0] and ok[1]:
                    lines[i][j]='|'
                elif ok[2] and ok[3]:
                    lines[i][j]='-'
                elif ok[0] and ok[2]:
                    lines[i][j]='7'
                elif ok[0] and ok[3]:
                    lines[i][j]='F'
                elif ok[1] and ok[2]:
                    lines[i][j]='J'
                else:
                    lines[i][j]='L'
ans = 0
for r in lines:
    print(*r,sep='')
for i in range(n):
    for j in range(m):
        ans += times[lines[i][j]]*(1+i+1000*j)
print(ans)
allowed = {'|':(0,1),'-':(2,3),'7':(0,2),'F':(0,3),'J':(1,2),'L':(1,3),'.':(0,1,2,3)}
model = cp_model.CpModel()
arcs = []
e = [[[None]*4 for _ in range(m)] for _ in range(n)]
for i in range(n):
    for j in range(m):
        if lines[i][j] == '#': continue
        for d in allowed[lines[i][j]]:
            ni = i+ds[d][0] 
            nj = j+ds[d][1]
            if 0 <= ni < n and 0 <= nj < m and lines[ni][nj] != '#' and (d ^ 1) in allowed[lines[ni][nj]]:
                v = model.new_bool_var('')
                arcs.append((i*m+j,ni*m+nj,v))
                e[i][j][d] = v
model.add_circuit(arcs)
solver = cp_model.CpSolver()
solver.solve(model)
for i in range(n):
    for j in range(m):
        if lines[i][j] != '.': continue
        ok = [0,0,0,0]
        for d in range(4):
            ni = i+ds[d][0] 
            nj = j+ds[d][1]
            if e[i][j][d] is not None and solver.value(e[i][j][d]):
                ok[d] = 1
            elif 0 <= ni < n and 0 <= nj < m and e[ni][nj][1-d] is not None and solver.value(e[ni][nj][1-d]):
                ok[d] = 1
        if ok[0] and ok[1]: 
            lines[i][j] = '|'
        elif ok[2] and ok[3]: 
            lines[i][j] = '-'
        elif ok[0] and ok[2]: 
            lines[i][j] = '7'
        elif ok[0] and ok[3]: 
            lines[i][j] = 'F'
        elif ok[1] and ok[2]: 
            lines[i][j] = 'J'
        else: 
            lines[i][j] = 'L'
ans = 0
for r in lines:
    print(*r,sep='')
for i in range(n):
    for j in range(m):
        ans += times[lines[i][j]]*(1+i+1000*j)
print(ans)
