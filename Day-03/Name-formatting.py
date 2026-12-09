name = input("Enter your full name: ")

clean_name = name.strip()

print("Clean name:", clean_name)
print("Uppercase:", clean_name.upper())
print("Lowercase:", clean_name.lower())
print("Title case:", clean_name.title())

print("Number of characters:", len(clean_name))

names = clean_name.split()

print("First name:", names[0])
print("Last name:", names[-1])