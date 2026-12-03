# Q1. Open an existing text file in read mode and display its contents.

# Create a sample file so that this program can run on its own
with open("sample.txt", "w") as file:
    file.write("Python is easy to learn.\n")
    file.write("File handling is useful.\n")
    file.write("Python was released in 1991!\n")
file = open("sample.txt", "r")
for line in file:
    print(line, end="")
file.close()
