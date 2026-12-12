print("======================================")
print("     VOWELS AND CONSONANTS COUNTER")
print("======================================")
text = input("\nEnter a string: ")
vowels = 0
consonants = 0
digits = 0
spaces = 0
special_characters = 0
vowel_letters = "aeiou"
for ch in text:
    if ch.isalpha():
        ch = ch.lower()
        if ch in vowel_letters:
            vowels += 1
        else:
            consonants += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special_characters += 1
total_characters = len(text)
print("\n======================================")
print("             FINAL RESULT")
print("======================================")

print("Original String       :", text)
print("Total Characters      :", total_characters)
print("Total Vowels          :", vowels)
print("Total Consonants      :", consonants)
print("Total Digits          :", digits)
print("Total Spaces          :", spaces)
print("Special Characters    :", special_characters)

print("======================================")
if vowels > consonants:
    print("Vowels are greater than consonants.")

elif consonants > vowels:
    print("Consonants are greater than vowels.")

else:
    print("Vowels and consonants are equal.")

print("\nThank you for using this program!")
