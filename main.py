def calculate_due(bill, payment):
    return bill - payment

bill = float(input("Enter bill amount: "))
payment = float(input("Enter payment amount: "))
due = calculate_due(bill, payment)
print(f"Due amount: {due}")