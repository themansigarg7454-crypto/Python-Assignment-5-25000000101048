# Q18. Write student details such as name, roll number and marks into a file.

name = input("Enter name: ")
roll = input("Enter roll number: ")
marks = input("Enter marks: ")
with open("student_details.txt", "w") as file:
    file.write(f"Name: {name}\n")
    file.write(f"Roll Number: {roll}\n")
    file.write(f"Marks: {marks}\n")
print("Details saved in student_details.txt")
