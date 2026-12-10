#Name: Yaroslav Pidlubnyi
#Assignment: Compound Interest With Loop
#Reflection:    I liked to see how works a loop with If elif else in my own code.
#               I Struggled with combining Loops with % in the FV=PV(1+r/m)*mt forlmula.
#               They are both repeat code, the loop for runs fixed number of times, but while loop runs until a condition is false.
#               I use both type for loop for i used for the months because knew the number and while for checks and goal cause did know the correct information.
#               6 loops in total.
#           1.How to format money with commas and decimals.
#           2.Using loops to calculate compund interest.
#           3.Using loops to count text and numeric until it's true.


#Input by using loops while and if, else statements


while True:
    try:
        fDepositYP = float(input("What is the Original Deposit (positive value):"))
        if fDepositYP > 0:
            break
        else:
            print("Input must a positive numeric value")
    except ValueError:
                print("Input must a positive numeric value")
while True:
    try:
        fInterestYP = float(input("What is the Interest Rate (positive value):"))
        if fInterestYP > 0:
            break
        else:
            print("Input must a positive numeric value")
    except ValueError:
            print("Input must a positive numeric value")
while True:
    try:
        iNumberOfMonthsYP = int(input("What is the Number of Months (positive value):"))
        if iNumberOfMonthsYP > 0:
            break
        else:
            print("Input must a positive numeric value")
    except ValueError:
            print("Input must a positive numeric value")
while True:
    try:
        fGoalYP = float(input("What is your Goal Amount (can enter 0 but not negative:"))
        if fGoalYP >= 0:
            break
        else:
            print("Input must 0 or greater")
    except ValueError:
            print("Input must 0 or greater")

# Calculate by using loop for and output
fInterestYP = (fInterestYP / 100) / 12
fBalanceYP = fDepositYP
for iNumberOfMonthYP in range (1, iNumberOfMonthsYP + 1):
    fBalanceYP += fBalanceYP * fInterestYP

    print(f"Month: {iNumberOfMonthYP:2d}  Account Balance is: $ {fBalanceYP:,.2f}")
# Calculate by using loop while and if statement and output
if fGoalYP > 0:
    fBalanceYP = fDepositYP
    iGoalOfMonthsYP = 0
    while fBalanceYP < fGoalYP:
        fBalanceYP += fBalanceYP * fInterestYP
        iGoalOfMonthsYP += 1
    print(f"It will take: {iGoalOfMonthsYP:,} months to reach the goal of $ {fGoalYP:,.2f}")


