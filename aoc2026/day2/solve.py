with open("in.txt", "r", encoding="utf-8") as file:
    lines = file.read().splitlines()
order = "roygbv"
neworder = "rvbgyo"
ind = 0
ans = 0
lines[0] = "".join(sorted(lines[0],key=lambda x: neworder.find(x)))
for c in lines[0]:
    cnt = 1
    ind += 1
    ind %= 6
    while order[ind] != c:
        ind += 1
        cnt +=1
        ind %= 6
    ans += cnt
print(ans)
