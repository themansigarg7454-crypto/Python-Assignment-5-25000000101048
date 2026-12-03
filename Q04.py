# Q4. Read a file line by line using the readline() function.

# Create a sample file so that this program can run on its own
with open("sample.txt", "w") as file:
    file.write("Python is easy to learn.\n")
    file.write("File handling is useful.\n")
    file.write("Python was released in 1991!\n")
with open("sample.txt", "r") as file:
    line = file.readline()
    while line:
        print(line, end="")
        line = file.readline()
