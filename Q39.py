# Q39. Write the contents of a file into another file in reverse character order.

# Create a sample file so that this program can run on its own
with open("sample.txt", "w") as file:
    file.write("Python is easy to learn.\n")
    file.write("File handling is useful.\n")
    file.write("Python was released in 1991!\n")
with open("sample.txt", "r") as source:
    content = source.read()
with open("reversed.txt", "w") as target:
    target.write(content[::-1])
print(content[::-1])
