     
year=int(input("Enter the year: "))
if (year%4==0 and year%100!=0) or (year%400==0):
        print(f"{year} is a leap year")
else:
        print(f"{year} is not a leap year")



#Ternary Operator - Find greater number
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

greater = num1 if num1 > num2 else num2
print(f"The greater number is: {greater}")
 
 

