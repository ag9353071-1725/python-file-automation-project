#Taking input from user
name = input("Enter your name")
course = input("Enter your course")

#Creating and writing to a file

with open("student_data.txt","w") as file:
    file.write(f"name: {name}\n")
    file.write(f"course: {course}\n")

print("File created successfully")

#Read the file 
with open("student_data.txt","r") as file:
    content=file.read()

print("Original Content:")
print(content)

#Transform content to uppercase
transformed_content=content.upper()

#write transformed content to new file

with open("processed_student_data.txt","w") as file:
    file.write(transformed_content)

print("processed file created successfully")

import os #import operating system
#rename the processsed file

os.rename("processed_student_data.txt","final_student_data.txt")

print("File renamed successfully")

import shutil

shutil.move("final_student_data.txt","archive/final_student_data.txt")

print("file moved successfully!")
