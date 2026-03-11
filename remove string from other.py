onestr= input("Enter string: ")
removestr = input("Enter string to be removed: ")
if removestr in onestr:
   str =  onestr.replace(removestr, "")
   print(str)
else:
    print(onestr)