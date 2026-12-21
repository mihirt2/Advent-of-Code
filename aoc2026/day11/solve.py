from collections import deque
import numpy as np
import heapq
import math
with open("in.txt", "r", encoding="utf-8") as file:
    arr = file.read().splitlines()
for i in [412, 415, 416, 421, 422, 423, 424, 429, 430, 433, 438, 441, 442, 447,
448, 449, 450, 455, 456, 459, 460, 463, 464, 469, 470, 471, 472, 477,
478, 481, 486, 489, 490, 495, 496, 497, 498, 503, 504, 507]:
    val = i
    for a in arr:
        x = a.split()
        if "if" in x:
            if x[7]=='<' and val >= int(x[8]):
                continue
            if x[7]=='>' and val <= int(x[8]):
                continue

        if x[3]=='+' and x[2]=='acc': val+=int(x[4])
        elif x[3]=='+' and x[4]=='acc': val+=int(x[2])
        elif x[3]=='-' and x[2]=="acc": val-=int(x[4])
        else: 
            val = int(x[2])-val
        print(val)
print(val)