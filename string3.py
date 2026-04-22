text="i love python programming"
print("position of 'p' in text:", text.find('python'))
new_text=text.replace("python","java")
print("after replacement:", new_text)


password=input("Enter your password: ")
if len(password) > 8:
    print(".")
    print(f"Length>=8: {length}")
print(f"Uppercase: {upper}")
print(f"Lowercase: {lower}")
print(f"Digit: {digit}")
print(f"Special: {special}")

if score < 2:
    strength = "Weak"
elif score < 4:
    strength = "Medium"
else:
    strength = "Strong"