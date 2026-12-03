# Q50. Create a text file, write data, read it, close it and finally delete it.

import os

file = open("temp_data.txt", "w+")
file.write("Temporary data for demonstration.\n")
file.seek(0)
print(file.read())
file.close()
print("File closed:", file.closed)
os.remove("temp_data.txt")
print("File deleted")
