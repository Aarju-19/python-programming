list1 = list(map(int, input("Enter elements of first list separated by space: ").split()))
list2 = list(map(int, input("Enter elements of second list separated by space: ").split()))
list3 = [num for num in list1 if num not in list2]
print("Third list (elements in first list but not in second list):")
print(list3)