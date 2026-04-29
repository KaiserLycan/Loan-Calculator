from math import ceil


def number_of_monthly_payments(principal):
    monthly_payment=int(input("Enter the monthly payments:\n> "))
    months_to_pay = ceil(principal/monthly_payment)
    print(f"\nit will take {months_to_pay} months to pay the loan")

def calculate_last_payment(principal, months, payments):
    return principal - (months-1) * payments

def monthly_payments(principal):
    number_of_months=int(input("Enter the number of months:\n> "))
    monthly_payment=principal/number_of_months
    if (monthly_payment % ceil(monthly_payment)) != 0:
        last_payments = calculate_last_payment(principal, number_of_months, ceil(monthly_payment))
        print(f"Your monthly payment = {ceil(monthly_payment)} and the last payment = {last_payments}.")
    else:
        print(f"Your monthly payment = {ceil(monthly_payment)}")



def main_program ():
    principal = int(input("Enter the load principal: \n> "))
    print("What do you want to calculate?",
          "type \"m\" - for number of monthly payments,",
          "type \"p\" - for the monthly payments:", sep="\n")
    choice = input("> ")
    if choice == "m":
        number_of_monthly_payments(principal)
    elif choice == "p":
        monthly_payments(principal)
    else:
        print("Invalid choice")

while True:
    main_program()
    print()
    print("Continue? y/n")
    choice = input("> ")
    if choice.lower() == "n":
        break