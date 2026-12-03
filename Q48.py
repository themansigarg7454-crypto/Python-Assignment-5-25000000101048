# Q48. Demonstrate the use of os.path.exists() and os.path.getsize().

import os

# Create a sample file so that this program can run on its own
with open("sample.txt", "w") as file:
    file.write("Python is easy to learn.\n")
    file.write("File handling is useful.\n")
    file.write("Python was released in 1991!\n")
if os.path.exists("sample.txt"):
    print("File exists")
    print("Size:", os.path.getsize("sample.txt"), "bytes")
else:
    print("File does not exist")
