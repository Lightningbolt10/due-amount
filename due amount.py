

bill_amount = float(input("Enter the total bill amount: "))
paid_amount = float(input("Enter the amount paid: "))


due_amount = bill_amount - paid_amount



print("Total Bill Amount:", bill_amount)
print("Amount Paid:", paid_amount)
print("Due Amount:", due_amount)


if due_amount == 0:
    print("Status: Bill fully paid ")
elif due_amount < 0:
    print("Status: Overpaid Please refund the extra.")
else:
    print("Status: Payment pending ")