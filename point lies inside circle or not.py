import math 
a = int(input("Enter x coordinate of centre: "))
b = int(input("Enter y coordinate of centre: "))
d = int(input("Enter x coordinate of point: "))
e = int(input("Enter y coordinate of point: "))
radius = int(input("Enter the radius of the circle: "))
distance = math.sqrt((a-d)**2 + (b-e)**2)
if distance == radius:
    print("Given point lies on the circle.")
elif distance > radius:
    print("Given point lies outside the circle.")
else:
    print("Given point lies inside the circle.")

