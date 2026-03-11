a = input("Enter the string: ")
length = len(a)
print("The 1st character is: ", a[0])
if length%2 !=0:
    i = length // 2
    print("Middle character is:", a[i])
else: 
    print("no middle character.")
print("The last character is: ", a[-1])