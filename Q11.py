# Q11. Create a new text file and write a welcome message into it.

with open("welcome.txt", "w") as file:
    file.write("Welcome to Python File Handling!\n")
print("Message written to welcome.txt")
