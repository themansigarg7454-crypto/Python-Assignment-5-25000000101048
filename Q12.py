# Q12. Write five student names into a text file.

names = ["Amit", "Priya", "Rahul", "Neha", "Vikas"]
with open("students.txt", "w") as file:
    for name in names:
        file.write(name + "\n")
print("Names written to students.txt")
