a = []
b =[]
for i in range(1,6):
   j =  int(input(f"Enter {i}th temperature value: "))
   a.append(j)
   k = 5/9 * (j - 32)
   b.append(k)
print("Temperature in celcius is ", b)