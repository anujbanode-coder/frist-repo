

from datetime import datetime
account_holder = "John Doe"
account_number = "1234567890"
bank_name = "National Bank"
branch = "Downtown Branch"
date = datetime.now().strftime("%B %d, %Y")

# Display bank statement header
print("=" * 50)
print("BANK STATEMENT HEADER")
print("=" * 50)
print(f"Bank Name:        {bank_name}")
print(f"Branch:           {branch}")
print(f"Account Holder:   {account_holder}")
print(f"Account Number:   {account_number}")
print(f"Date:             {date}")
print("=" * 50)