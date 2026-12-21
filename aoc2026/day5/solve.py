with open("in.txt", "r", encoding="utf-8") as file:
    lines = file.read().splitlines()
ans = 0
vals = set()
vals.add(0)
for j in range(100):
    newvals = vals.copy()
    for v in vals:
        for button in lines[0].split():
            if len(button)==3:
                newvals.add(int(str(v)+button[1]))
            elif button[1]=='*':
                newvals.add(v*int(button[2]))
            elif button[1]=='/':
                newvals.add(v//int(button[2]))
            elif button[2]=='-':
                currv = list(str(v))
                for i in range(len(currv)):
                    if currv[i]==button[1]:
                        currv[i] = button[4]
                newvals.add(int("".join(currv)))
            elif button[1]=='o':
                newvals.add(int(oct(v)[2:]))
            else:
                newvals.add(v//10)
    vals = set()
    for x in newvals:
        if x <= 9999:
            vals.add(x)
print(vals)
print(sum(vals))