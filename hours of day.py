hour = int(input("Enter the hour: "))
if hour in range(1,12):
      print(f"The time is {hour}:00 AM.")
elif hour in range(13,24):
      print(f"The time is {hour}:00 PM.")
elif hour == 12:
        print("Noon.")
elif hour ==24:
        print("Midnight.")
else:
        print("invalid time.")