import random 
a = []
b = []
flat = []
while True:
 i = random.randint(1,20)
 if i%2==0 and len(a) < 4:
     a.append(i)
 elif i%2!=0 and len(b) < 5:
     b.append(i)
 if len(a) ==4 and len(b) == 5:
     break
b.insert(3, a)
print(b)
flat = [item for sublist in b 
        for item in (sublist if isinstance(sublist, list) else [sublist])]
print("Flattened list:", flat)