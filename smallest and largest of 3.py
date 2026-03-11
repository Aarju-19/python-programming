a = int(input("Enter 1st number: "))
b = int(input("Enter 2nd number: "))
c = int(input("Enter 3rd number: "))
if a>b and a>c:
    print(a, "is largest.")
elif b>a and b>c:
    print(b, "is largest.") 
elif c>a and c>b:
    print(c, "is largest.")
if a<b and a<c:
    print(a, "is smallest.")
elif  b<a and b<c:
 print(b, "is smallest.") 
elif c<a and c<b:
 print(c, "is smallest.")