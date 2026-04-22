password=input("Enter your password: ")
if len(password) >=8:
  if password.isupper():
    print("password is weak")
  elif password.islower():
    print("password is weak")
  elif password.isdigit():
    print("password is weak")
  else:
    print("password is strong")
else:
  print("password is too short")