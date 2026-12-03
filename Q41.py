# Q41. Check whether a specified file exists using file-related functions.

import os

name = input("Enter file name: ")
if os.path.isfile(name):
    print("File exists")
else:
    print("File does not exist")
