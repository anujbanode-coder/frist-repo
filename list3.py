# Electricity Bill Calculator

# Get unit consumption from user
units = int(input("Enter electricity units consumed: "))

# Calculate bill based on tiered pricing
if units <= 100:
    bill = units * 3
elif units <= 200:
    bill = (100 * 3) + ((units - 100) * 5)
elif units <= 300:
    bill = (100 * 3) + (100 * 5) + ((units - 200) * 7)
else:  # units > 300
    bill = (100 * 3) + (100 * 5) + (100 * 7) + ((units - 300) * 10)

# Display the result
print(f"\nUnits Consumed: {units}")
print(f"Electricity Bill: ₹{bill}")
 