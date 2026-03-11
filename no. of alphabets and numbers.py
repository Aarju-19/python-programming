a = input("Enter a string: ")
alpha = 0
number = 0
for ch in a:
    if ('a' <= ch <= 'z') or ('A' <= ch <= 'Z'):
        alpha +=1
    elif '0' <= ch <= '9':
        number += 1
print("The number of alphabets is: ", alpha)
print("The number of digits is: ", number)