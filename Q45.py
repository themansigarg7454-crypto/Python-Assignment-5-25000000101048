# Q45. Create a new directory using the os module.

import os

folder = "my_folder"
if os.path.exists(folder):
    print("Directory already exists")
else:
    os.mkdir(folder)
    print("Directory created")
