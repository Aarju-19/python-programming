a = []
for i in range(1,6):
   j =  input(f"Enter {i}th string: ")
   a.append(j)
for i in range(len(a)):
    a[i] = a[i].upper()
print(a)