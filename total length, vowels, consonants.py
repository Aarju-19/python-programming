text = input("Enter a string: ")
vowel = 0
const = 0
for ch in text:
    if ch.lower() in "aeiou":
        vowel += 1
    elif ch.lower() not in "aeiou":
        const += 1    
print("Number of letters:", len(text))
print("Number of vowels:", vowel)
print("Number of consonants:", const)

