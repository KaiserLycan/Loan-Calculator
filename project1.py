principal = int(input("Enter the load principal: \n> "))
monthly_payments = int(input("Enter the monthly payments:\n> "))

months_to_pay = principal//monthly_payments

print(f"\nit will take {months_to_pay} months to repay the loan")