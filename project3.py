import math
import argparse

# parser
parser = argparse.ArgumentParser()
parser.add_argument("-p", "--principal", help="loan principal")
parser.add_argument("-i", "--interest", help="loan interest")
parser.add_argument("-a", "--payments", help="annuity payments")
parser.add_argument("-m", "--period", help="months to pay")
args = parser.parse_args()

# loan calculations

def calculate_annuity(principal, interest, periods):
    compound_factor = (interest + 1) ** periods
    payments = principal * ((interest * compound_factor)/ (compound_factor - 1))
    print(f"Your monthly payment = {round(payments)}!")

def calculate_principal(payments, interest, periods):
    compound_factor = (interest + 1) ** periods
    principal = payments / ((interest * compound_factor) / (compound_factor - 1))
    print(f"You loan principal = {round(principal)}!")

def calculate_number_of_payments(principal, interest, payments):
    periods = math.log((payments / (payments - interest * principal)), 1 + interest)
    years = math.ceil(periods // 12)
    remaining = math.ceil(periods % 12)
    print(f"It will take {years} years and {remaining} months to repay this loan!")


# execution

if args.principal is None:
    payments = float(args.payments)
    interest = (float(args.interest)/100) / 12
    period = float(args.period)
    calculate_principal(payments, interest, period)
elif args.period is None:
    principal = float(args.principal)
    interest = (float(args.interest)/100) / 12
    payments = float(args.payments)
    calculate_number_of_payments(principal, interest, payments)
elif args.payments is None:
    principal = float(args.principal)
    interest = (float(args.interest) / 100) / 12
    period = float(args.period)
    calculate_annuity(principal, interest, period)
else:
    print("Incorrect parameters")