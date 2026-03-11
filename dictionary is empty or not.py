n = int(input("enter the number of elements in d1: "))
d = {}
for i in range(n):
 key = int(input("Enter key: "))
 value = input("Enter value: ")
 d[key] = value
if not d:
    print("Dictionary is empty")
else:
    print("Dictionary is not empty")
