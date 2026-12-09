sentence = input("Enter a sentence: ")

characters = len(sentence)
words = len(sentence.split())
spaces = sentence.count(" ")

vowels = 0
consonants = 0
digits = 0

for ch in sentence.lower():

    if ch in "aeiou":
        vowels = vowels + 1

    elif ch.isalpha():
        consonants = consonants + 1

    elif ch.isdigit():
        digits = digits + 1

print("Total characters:", characters)
print("Total words:", words)
print("Total spaces:", spaces)
print("Total vowels:", vowels)
print("Total consonants:", consonants)
print("Total digits:", digits)