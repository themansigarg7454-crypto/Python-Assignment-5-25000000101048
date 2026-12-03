# Q47. Check whether a specified path represents a file or directory.

import os

path = input("Enter a path: ")
if os.path.isfile(path):
    print("It is a file")
elif os.path.isdir(path):
    print("It is a directory")
else:
    print("Path does not exist")
