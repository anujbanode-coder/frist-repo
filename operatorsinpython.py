num1=(int(input("Enter the first number: ")))
num2=(int(input("Enter the second number: ")))
print("Arithmetic operators in python")
print("Addition",num1 + num2)
print("Sub",num1 - num2)
print("Mul",num1 * num2)
print("Division",num1 / num2)
print ("Floor Division",num1 // num2)
print("Modulus",num1 % num2)

print("logical operators ")
print("both number",num1>0 and num2>0)
print("any number",num1>0 or num2>0)
print("first number not",not(num1>0))

print("assignment operators")
x=1
print("initial x",x)
x+=5
print("after x+=5",x)
print("after x*=2",)

print("operator Precedence")
result =num1 + num2 * 2
print("num1 + num2 * 2",result)
result2 = (num1 + num2) * 2  
print("(num1 + num2) * 2 =",result2)

#alwayas put int before input



name = input("Enter your name: ")
id = input("Enter your ID: ")
dept= input("Enter your department: ")
salary = input("Enter your salary: ")

print(f"Name: {name}")
print(f"ID: {id}")
print(f"Department: {dept}")
print(f"Salary: {salary}")  