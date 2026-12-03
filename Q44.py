# Q44. Delete an existing file using the os module.

import os

with open("delete_me.txt", "w") as file:
    file.write("Temporary file.\n")
os.remove("delete_me.txt")
print("File deleted")
