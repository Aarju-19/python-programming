import random
a = []
b = []
while len(a) < 50:
    i = random.randint(1, 30)
    a.append(i)
print(a)
for j in a:
    if a.count(j)>1:
        b.append(j)
result = [i for i in a if i not in b]
print(result)