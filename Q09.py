# Q9. Display only those lines of a file that contain a particular word.

# Create a sample file so that this program can run on its own
with open("sample.txt", "w") as file:
    file.write("Python is easy to learn.\n")
    file.write("File handling is useful.\n")
    file.write("Python was released in 1991!\n")
word = "Python"
with open("sample.txt", "r") as file:
    for line in file:
        if word in line:
            print(line, end="")
