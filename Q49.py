# Q49. Rename a text file and then display its contents.

import os

with open("draft.txt", "w") as file:
    file.write("This is the content of the renamed file.\n")
if os.path.exists("final.txt"):
    print("final.txt already exists, so the file was not renamed")
else:
    os.rename("draft.txt", "final.txt")
    with open("final.txt", "r") as file:
        print(file.read())
