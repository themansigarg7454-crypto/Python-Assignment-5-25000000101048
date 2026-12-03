# Q30. Demonstrate close() and check whether a file is closed.

# Create a sample file so that this program can run on its own
with open("sample.txt", "w") as file:
    file.write("Python is easy to learn.\n")
    file.write("File handling is useful.\n")
    file.write("Python was released in 1991!\n")
file = open("sample.txt", "r")
print("Is closed?", file.closed)
file.close()
print("Is closed?", file.closed)
