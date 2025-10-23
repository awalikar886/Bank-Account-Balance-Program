
initial_balance = float(input("Enter Initial Balance: ₹"))
deposit = float(input("Enter Deposit Amount: ₹"))

new_balance = initial_balance + deposit

print(f"Initial Balance: ₹{initial_balance:.0f}")
print(f"Deposit: ₹{deposit:.0f}")
print(f"New Balance after deposit: ₹{new_balance:.0f}")

withdraw = float(input("Enter Withdrawal Amount: ₹"))
if withdraw > new_balance:
    print("Insufficient funds! Transaction cancelled.")
    final_balance = new_balance
else:
    final_balance = new_balance - withdraw

print(f"Withdraw: ₹{withdraw:.0f}")
print(f"Final Balance: ₹{final_balance:.0f}")
