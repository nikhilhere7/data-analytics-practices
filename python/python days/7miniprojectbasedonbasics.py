# miniproject based on basics :student grade calculate 
# a program that:
# 1. takes input of student name,roll_no and marks in 3 subjects 
# 2.calculate total marks ,percentage and grade 
# 3.uses if-else to decide the grade 
# 4.uses loops to handl multiple student 
# 5.uses string operatorns 
# 6.uses type casting 

student_name=str(input("Enter your name :"))
roll_no=int(input("Enter your roll no:"))

subject1=0
subject2=0
subject3=0

if subject1 > 100 or subject1 < 1:
    print("marks cant be more then 100 or negative")
subject1=float(input("Enter your 1st subject marks:"))

if subject2 > 100 or subject2 < 1:
    print("marks cant be more then 100 or negative")
subject2=float(input("Enter your 2nd subject marks:"))

if subject3 > 100 or subject3 < 1:
    print("marks cant be more then 100 or negative")
subject3=float(input("Enter your 3rd subject marks:"))


total=subject1+subject2+subject3
percentage=(total/300)*100


print(f"name of the student is:",student_name)
print(f"roll.no is",roll_no)
print(f"student name:",student_name,"total is",total/300)
print(f"percentage is:{percentage:.2f}%") 

