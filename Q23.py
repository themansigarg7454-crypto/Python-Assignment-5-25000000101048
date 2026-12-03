# Q23. Demonstrate opening a file in append mode (a).

with open("append_demo.txt", "a") as file:
    print("Mode:", file.mode)
    file.write("Added using a mode.\n")
