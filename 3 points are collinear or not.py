a = int(input("Enter 1st x coordinate: "))
b = int(input("Enter 2nd x coordinate: "))
c = int(input("Enter 3rd x coordinate: "))
d = int(input("Enter 1st y coordinate: "))
e = int(input("Enter 2nd y coordinate: "))
f = int(input("Enter 3rd y coordinate: "))
area = 1/2*(a*(d-e)+ b*(e-f)+ c*(f-d))
if area==0:
    print("Points are collinear.")
else:
    print("Points are not collinear.") 