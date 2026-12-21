from collections import Counter
arr = []
with open("input.txt", "r", encoding="utf-8") as file:
    for line in file:
        arr.append(int(line))
c = Counter(arr)
c = c.most_common()
print(c)
