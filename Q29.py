# Q29. Read a file from a specified file pointer position.

# Create a sample file so that this program can run on its own
with open("sample.txt", "w") as file:
    file.write("Python is easy to learn.\n")
    file.write("File handling is useful.\n")
    file.write("Python was released in 1991!\n")
position = 7
with open("sample.txt", "r") as file:
    file.seek(position)
    print(file.read())
