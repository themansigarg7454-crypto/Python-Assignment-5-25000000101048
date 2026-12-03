# Q37. Display only those lines that start with a particular character.

# Create a sample file so that this program can run on its own
with open("sample.txt", "w") as file:
    file.write("Python is easy to learn.\n")
    file.write("File handling is useful.\n")
    file.write("Python was released in 1991!\n")
character = "P"
with open("sample.txt", "r") as file:
    for line in file:
        if line.startswith(character):
            print(line, end="")
