print("\n" + "="*50 + "\n" )
name=input("Enter your name: ")
marks=int(input("Enter your marks: "))
age=int(input("Enter your age: "))
attendance=int(input("Enter your attendance " ))
has_id=input("Do you have ID")

print("\n" + "="*50 + "\n" )
#if statment 
if marks>=40:
    print(f"you have passed the exam")
if attendance>=75:
    print("you have good attendance")
else:
    print("you have poor attendance")
    
if has_id=="yes":
    print("you have ID")

print("\n" + "="*50 + "\n" )



#if elif_else
if marks>90:
    grade="A"
elif marks>80:
    grade="B"
elif marks>70:  
    grade="C"
elif marks>60:  
    grade="D"
else:   
    grade="F"
print(f"your grade is {grade}")
print("\n" + "="*50 + "\n" )



if marks>=40 and attendance>=75 and has_id=="yes":
    print("ALLOW FOR FINAL EXAM") 
else:
    print("NOT ALLOWED FOR FINAL EXAM") 
    #CHINED CPMPARISION
    if 18<=age<=25:
        print("AGE IS VALIDE STUDENT RANGE")
    else:
        print("AGE IS NOT IN VALID RANGE")
    #TERNARY OPERATOR
    result = "PASS" if marks>=40 else "FAIL"
    print(f"your result is {result}")







    year=int(input("Enter the year: "))
    if (year%4==0 and year%100!=0) or (year%400==0):
        print(f"{year} is a leap year")
    else:
        print(f"{year} is not a leap year")