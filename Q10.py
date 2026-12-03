# Q10. Display the contents of a file in reverse order of lines.

# Create a sample file so that this program can run on its own
with open("sample.txt", "w") as file:
    file.write("Python is easy to learn.\n")
    file.write("File handling is useful.\n")
    file.write("Python was released in 1991!\n")
with open("sample.txt", "r") as file:
    lines = file.readlines()
for line in reversed(lines):
    print(line, end="")
