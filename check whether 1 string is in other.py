a = input("Enter 1st string: ")
b = input("Enter 2nd string: ")
if a in b:
    print("2nd string contains 1st string.")
elif b in a:
    print("1st string contains 2nd string.")
else: 
    print("the strings do not contain each other.")