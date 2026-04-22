# Simple Report Generator

# ============== HEADER ==============
print("=" * 50)
print("SALES REPORT - Q1 2026")
print("=" * 50)
print()

# ============== TABLE HEADER ==============
print("Item".ljust(20) + "Quantity".ljust(15) + "Price".ljust(15))
print("-" * 50)

# ============== TABLE DATA ==============
data = [
    ("Laptop", 5, 1200),
    ("Mouse", 12, 25),
    ("Keyboard", 8, 75),
    ("Monitor", 3, 350),
    ("Headphones", 10, 80)
]

total_quantity = 0
total_price = 0

for item, qty, price in data:
    total_qty_price = qty * price
    print(f"{item:<20} {qty:<15} ${price:<14}")
    total_quantity += qty
    total_price += total_qty_price

# ============== FOOTER ==============
print("-" * 50)
print(f"{'TOTAL':<20} {total_quantity:<15} ${total_price:<14}")
print("=" * 50)
print(f"Report Generated: 2026-04-05")
print()