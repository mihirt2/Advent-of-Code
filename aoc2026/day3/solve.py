with open("in.txt", "r", encoding="utf-8") as file:
    lines = file.read().splitlines()
n = len(lines)
cnt = 0
center = 0
print(n)
for i in range(n):
    for j in range(n):
        if lines[i][j] != "#": continue
        for dx in range(n):
            for dy in range(1,n):
                if i+dx >= n or j+dy >= n or i-dy < 0 or j+dx >= n or i+dx-dy >= n or i+dx-dy <0 or j+dy+dx >= n: continue
                if(lines[i+dx][j+dy] == "#" and lines[i-dy][j+dx] == "#" and lines[i+dx-dy][j+dy+dx] == "#"):
                    cnt += 1
print(cnt) 
