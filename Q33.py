# Q33. Count the number of digits and special characters in a text file.

# Create a sample file so that this program can run on its own
with open("sample.txt", "w") as file:
    file.write("Python is easy to learn.\n")
    file.write("File handling is useful.\n")
    file.write("Python was released in 1991!\n")
digits = special = 0
with open("sample.txt", "r") as file:
    for ch in file.read():
        if ch.isdigit():
            digits += 1
        elif not ch.isalpha() and not ch.isspace():
            special += 1
print("Digits:", digits)
print("Special characters:", special)
