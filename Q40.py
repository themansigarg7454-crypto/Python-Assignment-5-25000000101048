# Q40. Merge the contents of two text files into a third file.

with open("file1.txt", "w") as file:
    file.write("Content of the first file.\n")
with open("file2.txt", "w") as file:
    file.write("Content of the second file.\n")
with open("merged.txt", "w") as merged:
    for name in ["file1.txt", "file2.txt"]:
        with open(name, "r") as file:
            merged.write(file.read())
with open("merged.txt", "r") as file:
    print(file.read())
