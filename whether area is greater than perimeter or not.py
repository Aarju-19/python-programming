l = int(input("Enter the length of rectangle: "))
b = int(input("Enter the breadth of rectangle: "))
area = l*b
perimeter = 2*(l+b)
if area> perimeter:
    print("Area is greater than perimeter.")
else:
    print("Perimeter is greater than area.")