# Q27. Display the current file pointer position using tell().

# Create a sample file so that this program can run on its own
with open("sample.txt", "w") as file:
    file.write("Python is easy to learn.\n")
    file.write("File handling is useful.\n")
    file.write("Python was released in 1991!\n")
with open("sample.txt", "r") as file:
    print("Position at start:", file.tell())
    file.read(5)
    print("Position after reading 5 characters:", file.tell())
