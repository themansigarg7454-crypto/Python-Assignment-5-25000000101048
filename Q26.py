# Q26. Demonstrate opening a file in append and read mode (a+).

with open("aplus.txt", "a+") as file:
    file.write("Added using a+ mode.\n")
    file.seek(0)
    print(file.read())
