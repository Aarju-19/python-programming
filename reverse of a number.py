a= int(input("Enter any number:"))
digit = 0
rev = 0
while a>0:
    digit = a%10
    a= a//10
    rev = rev * 10 + digit
print(rev)