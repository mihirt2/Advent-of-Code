with open("in.txt", "r", encoding="utf-8") as file:
    lines = file.read().splitlines()
ans = 0
s = []
for line in lines:
    for c in line:
        s.append(c)
n = len(s)
while len(s) < 2**15:
    s.append('?')
print(len(s))
for trylen in range(1,n+1):
    slots = [None]*n
    ok = 1
    for i in range(n):
        if s[i]=='?': continue
        if slots[i%trylen] is None:
            slots[i%trylen] = s[i]
        else:
            if slots[i%trylen] != s[i]:
                ok = 0
                break
    if ok:
        break
print(trylen)
ans += trylen

print(ans)