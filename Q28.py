# Q28. Change the file pointer position using seek().

# Create a sample file so that this program can run on its own
with open("sample.txt", "w") as file:
    file.write("Python is easy to learn.\n")
    file.write("File handling is useful.\n")
    file.write("Python was released in 1991!\n")
with open("sample.txt", "r") as file:
    file.seek(7)
    print("Position:", file.tell())
    file.seek(0)
    print("Position:", file.tell())
