a = input("Enter any string: ")
result = ''
upper = ''
lower =''
length = len(a)
for i in range(length):
    if a[i] >= 'a' and a[i] <= 'z':
        result += chr(ord(a[i]) - 32)
    elif a[i] >= 'A' and a[i] <= 'Z':
        result += chr(ord(a[i]) + 32)
    else:
     result += a[i]
print("Toggle case is:", result)
for j in range(length):
   if a[j] >= 'a' and a[j] <= 'z':
        upper += chr(ord(a[j]) - 32)
   else:
      upper += a[j]
print("Upper case is: ", upper)
for k in range(length):
   if a[k] >= 'A' and a[k] <= 'Z':
     lower += chr(ord(a[k]) + 32)
   else:
      lower+= a[k]
print("Lower case is:", lower)