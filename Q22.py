# Q22. Demonstrate opening a file in write mode (w).

with open("write_demo.txt", "w") as file:
    print("Mode:", file.mode)
    file.write("Written using w mode.\n")
