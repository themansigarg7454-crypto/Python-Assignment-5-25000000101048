# Q25. Demonstrate opening a file in write and read mode (w+).

with open("wplus.txt", "w+") as file:
    file.write("Written using w+ mode.\n")
    file.seek(0)
    print(file.read())
