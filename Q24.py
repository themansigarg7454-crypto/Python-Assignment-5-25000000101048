# Q24. Demonstrate opening a file in read and write mode (r+).

# Create a sample file so that this program can run on its own
with open("sample.txt", "w") as file:
    file.write("Python is easy to learn.\n")
    file.write("File handling is useful.\n")
    file.write("Python was released in 1991!\n")
with open("sample.txt", "r+") as file:
    print(file.read())
    file.write("Added using r+ mode.\n")
    file.seek(0)
    print(file.read())
