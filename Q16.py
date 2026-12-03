# Q16. Demonstrate the difference between write mode and append mode.

with open("modes.txt", "w") as file:
    file.write("First\n")
with open("modes.txt", "w") as file:
    file.write("Second\n")  # old content is erased
with open("modes.txt", "r") as file:
    print("After write mode:")
    print(file.read())
with open("modes.txt", "a") as file:
    file.write("Third\n")  # old content is kept
with open("modes.txt", "r") as file:
    print("After append mode:")
    print(file.read())
