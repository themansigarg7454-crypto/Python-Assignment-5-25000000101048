# Q32. Count the number of uppercase and lowercase letters in a file.

# Create a sample file so that this program can run on its own
with open("sample.txt", "w") as file:
    file.write("Python is easy to learn.\n")
    file.write("File handling is useful.\n")
    file.write("Python was released in 1991!\n")
upper = lower = 0
with open("sample.txt", "r") as file:
    for ch in file.read():
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1
print("Uppercase:", upper)
print("Lowercase:", lower)
