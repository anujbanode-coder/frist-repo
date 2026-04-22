# Time Converter - Total Seconds to Minutes and Remaining Seconds

print("\n" + "="*50 + "\n" )
totalseconds = 367

# Calculate minutes using floor division (//)
minutes = totalseconds // 60

# Calculate remaining seconds using modulo (%)
remainingseconds = totalseconds % 60

print(f"Total Seconds: {totalseconds}")
print(f"Minutes: {minutes}")
print(f"Remaining Seconds: {remainingseconds}")










print("\n" + "="*50 + "\n" )
# Tax Calculator - Apply Discount and GST

# Original price
price = 1200

# Apply 15% discount
discount_percentage = 15
discount_amount = price * (discount_percentage / 100)
price_after_discount = price - discount_amount

# Add 18% GST
gst_percentage = 18
gst_amount = price_after_discount * (gst_percentage / 100)
final_amount = price_after_discount + gst_amount

# Display results
print(f"Original Price: ₹{price}")
print(f"Discount (15%): ₹{discount_amount}")
print(f"Price After Discount: ₹{price_after_discount}")
print(f"GST (18%): ₹{gst_amount}")
print(f"Final Amount: ₹{final_amount}")
print("\n" + "="*50 + "\n" )