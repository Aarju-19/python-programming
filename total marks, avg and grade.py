present = input("Candidate was present or absent (yes or no): ")

a = int(input("Enter marks of 1st subject: "))
b = int(input("Enter marks of 2nd subject: "))
c = int(input("Enter marks of 3rd subject: "))
total = a + b + c
avg = total / 3
print("The total marks are:", total)
print("The average marks are:", avg)
if present.lower() == "no":
    print("Grade: NA (Absent)")
else:
    if a < 40 or b < 40 or c < 40:
        print("Grade: Fail")
    if a >= 80:
        print("Grade of sub 1: O")
    elif a >= 70:
        print("Grade of sub 1: A+")
    elif a >= 60:
        print("Grade of sub 1: A")
    elif a >= 55:
        print("Grade of sub 1: B+")
    elif a >= 50:
        print("Grade of sub 1: B")
    elif a >= 45:
        print("Grade of sub 1: C")
    elif a >= 40:
        print("Grade of sub 1: P")
    if b >= 80:
        print("Grade of sub 2: O")
    elif b >= 70:
        print("Grade of sub 2: A+")
    elif b >= 60:
        print("Grade of sub 2: A")
    elif b >= 55:
        print("Grade of sub 2: B+")
    elif b >= 50:
        print("Grade of sub 2: B")
    elif b >= 45:
        print("Grade of sub 2: C")
    elif b >= 40:
        print("Grade of sub 2: P")
    if c >= 80:
        print("Grade of sub 3: O")
    elif c >= 70:
        print("Grade of sub 3: A+")
    elif c >= 60:
        print("Grade of sub 3: A")
    elif c >= 55:
        print("Grade of sub 3: B+")
    elif c >= 50:
        print("Grade of sub 3: B")
    elif c >= 45:
        print("Grade of sub 3: C")
    elif c >= 40:
        print("Grade of sub 3: P")
