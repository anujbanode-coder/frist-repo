#my BMI calculator
weight=40.2
height=1.5
bmi = weight / (height * height)
print(f"Weight: {weight} kg")   
print(f"Height: {height} m")    
print(f"BMI: {bmi:.2f}")



# bank balace calculatoras string to float conversion
print ("*" * 50)
balance = "15000.75"
diposited_amount= "2500.25"
balance = float(balance)

diposited_amount = float(diposited_amount)

new_balance = balance + diposited_amount
print(f"Current Balance: rs{balance:.2f}")
print(f"Deposited Amount: rs{diposited_amount:.2f}")
print(f"New Balance: rs{new_balance:.2f}")
print ("*" * 50)



#temperature converter
print ("*" * 50)
celsius = 25
celsius = float(celsius)    

fahrenheit = (celsius * 9/5) + 32
print(f"Temperature in Fahrenheit: {fahrenheit:.2f} °F")
print ("*" * 50)