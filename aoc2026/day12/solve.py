from collections import deque
import numpy as np
import heapq
import math
from enum import Enum
from collections import defaultdict
# 0 -> left, 1 -> down, 2 -> right, 3-> up

U = 0
L = 1
D = 2
R = 3

NUMR = 36
DEPTH = 8
adj = defaultdict(list) # (character) -> list of pairs (incoming,outgoing,length)
rooms = []
cells = [[] for _ in range(NUMR)] 
recursive_cells = [[] for _ in range(NUMR)]
with open("in.txt", "r", encoding="utf-8") as file:
    arr = file.read().splitlines()
n = len(arr[2])
mid = n//2
ind = 0
dirs = [(1,0),(0,1),(-1,0),(0,-1)]
for j in range(NUMR):
    header = arr[ind]
    room = header.split('"')[1]
    rooms.append(room)
    ind += 2
    for i in range(n):
        recursive_cells[j].append(arr[ind])
        ind+=1
    ind+=1
    for i in range(n):
        cells[j].append(arr[ind])
        ind+=1
    ind += 2
print(rooms)
starting_positions = [(0,mid),(mid,0),(n-1,mid),(mid,n-1)] 
for i in range(NUMR):
    for j in range(4):
        q = deque()
        distance = {}
        q.append((starting_positions[j],0))
        while q:
            (a,b),dist = q.popleft()
            if (a,b) in distance:
                continue
            if a >= n or a < 0 or b >= n or b < 0:
                continue
            if cells[i][a][b] == '#': continue
            distance[(a,b)] = dist
            for dir in dirs:
                q.append(((a+dir[0],b+dir[1]),dist+1))
        for newdir in range(4):
            if starting_positions[newdir] in distance and newdir != j:
                adj[(i,j,newdir)] = distance[starting_positions[newdir]]

print(adj)
INF = 10**18
for rec in range(DEPTH+1):
    newadj = {} # takes in 3-tuple (room,s_in,s_out)
    for region in range(NUMR):
        macro_dist = {}
        heap = []
        current_adj = defaultdict(list)
        for i in range(n):
            for j in range(n):
                curr_room = rooms.index(recursive_cells[region][i][j])
                for dir in range(4):
                    for newdir in range(4):
                        if (curr_room,dir,newdir) in adj.keys():
                            current_adj[(i,j,dir)].append(((i,j,newdir),adj[(curr_room,dir,newdir)]))
                        if dir == U and newdir == D and i > 0:
                            current_adj[(i,j,dir)].append(((i-1,j,newdir),1))
                        if dir == D and newdir == U and i < n-1:
                            current_adj[(i,j,dir)].append(((i+1,j,newdir),1))
                        if dir == L and newdir == R and j > 0:
                            current_adj[(i,j,dir)].append(((i,j-1,newdir),1))
                        if dir == R and newdir == L and j < n-1:
                            current_adj[(i,j,dir)].append(((i,j+1,newdir),1))
        for s_in in range(4):
            currdist = defaultdict(lambda: INF)
            heapq.heappush(heap,(0,(starting_positions[s_in][0],starting_positions[s_in][1],s_in)))
            while heap:
                dist,(i,j,dir) = heapq.heappop(heap)
                state = (i,j,dir)
                if currdist[state] <= dist:
                    continue
                currdist[state] = dist
                for new_state,new_dist in current_adj[state]:
                    heapq.heappush(heap,(dist+new_dist,new_state))
            for newdir in range(4):
                ending_position = starting_positions[newdir]
                newadj[(region,s_in,newdir)] = currdist[(ending_position[0],ending_position[1],newdir)]
    adj = newadj
print(adj[(rooms.index('T'),L,R)])
