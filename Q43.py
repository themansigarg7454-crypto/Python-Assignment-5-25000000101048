# Q43. Rename an existing file using the os module.

import os

with open("old_name.txt", "w") as file:
    file.write("File to be renamed.\n")
if os.path.exists("new_name.txt"):
    print("new_name.txt already exists, so the file was not renamed")
else:
    os.rename("old_name.txt", "new_name.txt")
    print("File renamed to new_name.txt")
