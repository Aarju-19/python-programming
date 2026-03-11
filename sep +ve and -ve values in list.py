import random
a = []
b = []
c = []
while len(a) < 30:
    i = random.randint(-50, 50)
    a.append(i)
for i in a:
    if i < 0:
        b.append(i)
    elif i>=0:
        c.append(i)
print("list: ", a)
print("list of +ve integers: ", c)
print("list of -ve integers: ", b)