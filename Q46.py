# Q46. Display all filenames present in a specified directory.

import os

path = "."  # current directory
for name in os.listdir(path):
    if os.path.isfile(os.path.join(path, name)):
        print(name)
