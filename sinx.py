a = float(input("Enter the angle in radians: "))
n = int(input("Enter number of terms: "))
term = a
sinx= a
for i in range(1, n):
    term = term * (-a * a) / ((2*i) * (2*i + 1))
    sinx += term
print("sin(x): ", sinx)