import random
a = []
while len(a) < 20:
    i = random.randint(1, 100)
    a.append(i)
print(a)
n = int(input("Enter any number: "))
if n in a:
 k = a.count(n)
 print(f"{n} occurred {k} times.")
else:
   print("entered number is not part of the list")