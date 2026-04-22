name=input("Enter your name: ")
marks=(input("Enter your marks: "))

print(f"\nusing F_string")
print(f"Name: {name} scored {marks} marks")

print(f"\nusing str.format()")
print("Name: {} scored {} marks".format(name, marks))

print(f"\nusing %formatting____")
print("name",name,"marks",marks,sep="|",end="<__endhere>\n")
print("\n__text alignment__")

print (name.ljust(15,"_"))
print (name.rjust(15,"_"))
print (name.center(15,"_"))

x="5"
print(x.rjust(3,"0"))  # Output: "005"
