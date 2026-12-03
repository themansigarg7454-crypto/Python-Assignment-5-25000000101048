# Q13. Write multiple lines into a file using the writelines() function.

lines = ["First line\n", "Second line\n", "Third line\n"]
with open("lines.txt", "w") as file:
    file.writelines(lines)
print("Lines written to lines.txt")
