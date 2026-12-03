# Q42. Display the name and other available information of a file.

import os
import time

# Create a sample file so that this program can run on its own
with open("sample.txt", "w") as file:
    file.write("Python is easy to learn.\n")
    file.write("File handling is useful.\n")
    file.write("Python was released in 1991!\n")
with open("sample.txt", "r") as file:
    print("Name  :", file.name)
    print("Mode  :", file.mode)
print("Closed:", file.closed)
info = os.stat("sample.txt")
print("Size  :", info.st_size, "bytes")
print("Last modified:", time.ctime(info.st_mtime))
print("Full path    :", os.path.abspath("sample.txt"))
