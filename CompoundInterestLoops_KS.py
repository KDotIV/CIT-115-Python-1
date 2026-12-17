'''
Name: Kyle Small
Assignment: Compound Interests Loops
Reflection:

'''

import math

while True:
    try:
        fDepositKS = float(input("Enter the starting deposit: "))
    except ValueError:
        print("Error: Deposit must be numeric.")
        continue

    if not math.isfinite(fDepositKS) or fDepositKS <= 0:
        print("Error: Deposit must be a finite number greater than 0.")
    else:
        break

while True:
    try:
        fInterestRateKS = float(input("Enter the annual interest rate percentage: "))
    except ValueError:
        print("Error: Interest rate must be numeric.")
        continue

    if not math.isfinite(fInterestRateKS) or fInterestRateKS <= 0:
        print("Error: Interest rate must be a finite number greater than 0.")
    else:
        break

while True:
    try:
        intNumberOfMonths = int(input("Enter the number of months: "))
    except ValueError:
        print("Error: Number of months must be a whole number.")
        continue

    if intNumberOfMonths <= 0:
        print("Error: Number of months must be greater than 0.")
    else:
        break

while True:
    try:
        fSavingsGoalKS = float(input("Enter the savings goal: "))
    except ValueError:
        print("Error: Goal must be numeric.")
        continue
    
    if fSavingsGoalKS < fDepositKS and fSavingsGoalKS != 0:
        print("Error: Goal cannot be lower than the initial deposit")
        continue
    
    if not math.isfinite(fSavingsGoalKS) or fSavingsGoalKS < 0:
        print("Error: Goal must be a finite number that is 0 or greater.")
    else:
        break

fInterestDecimalKS = fInterestRateKS / 100
fMonthlyRateKS = fInterestDecimalKS / 12

fAccountBalanceKS = fDepositKS
print("\nMonthly account balances:")

for intMonth in range(1, intNumberOfMonths + 1):
    fAccountBalanceKS = fDepositKS * (1 + fMonthlyRateKS) ** intMonth
    print(f"Month {intMonth}: Account Balance: ${fAccountBalanceKS:,.2f}")

fAccountBalanceKS = fDepositKS
intMonthsToGoalKS = 0

while fAccountBalanceKS < fSavingsGoalKS:
    intMonthsToGoalKS = intMonthsToGoalKS + 1
    fAccountBalanceKS = fDepositKS * (1 + fMonthlyRateKS) ** intMonthsToGoalKS

if fSavingsGoalKS > 0:
    print(f"\nIt will take {intMonthsToGoalKS:,} months to reach your goal of ${fSavingsGoalKS:,.2f}.")
