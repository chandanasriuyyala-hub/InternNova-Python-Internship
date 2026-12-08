name=input("Enter student name:")
roll_number=input("Enter roll number:")
age=input("Enter age:")
branch=input("Enter branch:")
marks1=float(input("Enter subject 1 marks:"))
marks2=float(input("Enter subject 2 marks:"))
marks3=float(input("Enter subject 3 marks:"))

total= marks1 + marks2 + marks3
Average= total / 3

print("\n---Student Information---")
print("Name:",name)
print("Roll number:",roll_number)
print("Age:",age)
print("Branch:",branch)
print("Total Marks:",total)
print("Average Marks:",Average)