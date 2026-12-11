#Yaroslav Pidlubnyi
#Assignment: Final Project
#Reflection: I liked in this assignment to see how banking system working from inside code by using functions and looping.
#           I got struggled on by formating output table neatly with borders and making sure my code is working when tested it.
#           In this semester a learned the fundamentals of Python programming like organize code into functions, validate user input using try and except blocks also keep files in lists and save formated reports into a text files.Also i learned stings as a basic programming feature.
#           My previous code assignments helped me prepare for this final project like Compund Interest for Calculation, lists Real Estate Analyzer for function also i used your recomandations for output files in .txt from Paint Job With Functions assignment.







#Prompt function programm for input

def PromptForInput(sPromptYP):
    while True:
        try:
            fAmountYP = float(input(sPromptYP))
            if fAmountYP > 0:
                return fAmountYP
            else:
                print("Enter a number that is > 0")
        except ValueError:
            print("Enter a number that is > 0")
#Deposit functiom          
def Deposit(fBalanceYP, lstHistoryYP):
    fDepositYP = PromptForInput("Enter deposit amount: ")
    fBalanceYP = fBalanceYP + fDepositYP
    sRecordYP = "| {:<15} $ {:>12,.2f} |".format("Deposited:", fDepositYP)
    lstHistoryYP.append(sRecordYP)
    print("Deposit successful! New balance: $ {:>10,.2f}".format(fBalanceYP))
    return fBalanceYP
#Withdraw function
def Withdraw(fBalanceYP, lstHistoryYP):
    fWithdrawYP = PromptForInput("Enter withdrawal amount: ")
    if fWithdrawYP > fBalanceYP:
        print("Insufficient funds.")
    else:
        fBalanceYP = fBalanceYP - fWithdrawYP
        sRecordYP = "| {:<15} $ {:>12,.2f} |".format("Withdrew:", fWithdrawYP)
        lstHistoryYP.append(sRecordYP)
        print("Withdrawal successful! New balance: $ {:>10,.2f}".format(fBalanceYP))
    return fBalanceYP
#Check Balance function
def CheckBalance(fBalanceYP):
    print("Your current balance is: $ {:>10,.2f}".format(fBalanceYP))
#View transaction history    
def TransactionHistory(lstHistoryYP):
    print("Transaction History:")
    print("+-----------------------------------+")
    for sItemYP in lstHistoryYP:
        print(sItemYP)
    print("+-----------------------------------+")
#Applying interest calculation
def InterestApplication(fBalanceYP, lstHistoryYP):
    if fBalanceYP == 0:
        print("Balance is 0. No interest will be calculated.")
        return fBalanceYP

    fRateYP = PromptForInput("Enter interest rate: ")
    fInterestYP = fBalanceYP * (fRateYP / 100 / 12)
    fBalanceYP = fBalanceYP + fInterestYP
    sRecordYP = "| {:<15} $ {:>12,.2f} |".format("Interest:", fInterestYP)
    lstHistoryYP.append(sRecordYP)
    print("Interest applied: {:>10,.2f}! New balance: $ {:>10,.2f}".format(fInterestYP, fBalanceYP))
    return fBalanceYP

def ProduceStatement(lstHistoryYP, fBalanceYP):
    sNewLineYP = """
"""
    sReportYP = "Yaroslav Pidlubnyi's Python Mini Banking System" + sNewLineYP
    if len(lstHistoryYP) == 0:
        sReportYP = sReportYP + "Number of transactions: 0." + sNewLineYP
        sReportYP = sReportYP + "Ending Balance: {:>10,.2f}".format(fBalanceYP) + sNewLineYP
    else:
        sReportYP = sReportYP + "Transaction History:" + sNewLineYP
        sReportYP = sReportYP + "+----------------------------------+" + sNewLineYP
        for sItemYP in lenHistoryYP:
            sReportYP = sReportYP +sItemYP + sNewLineYP
        sReportYP = sReportYP + "+----------------------------------+" + sNewLineYP
        sReportYP = sReportYP + "Number of transactions: {}.".format(len(lstHistoryYP)) + sNewLineYP
        sReportYP = sReportYP + "Ending Balance: {:>10,.2f}".format(fBalanceYP) + sNewLineYP

    try:
        hdlOutputYP = open("ypBankStatement.txt", "w")
        hdlOutputYP.write(sReportYP)
        hdlOutputYP.close()
    except Exception:
        print("Error occurred while saving report.")
#Main function for output menu        
def main():
    fBalanceYP = 0.0
    lstHistoryYP = []
    sOptionYP = ""

    while sOptionYP != "6":
        print()
        print("Welcome to Yaroslav Pidlubnyi's Python Mini Banking System")
        print("1. Deposit Money")
        print("2. Withdraw Money")
        print("3. Check Balance")
        print("4. View Transaction History")
        print("5. Calculate and Apply Interest")
        print("6. Exit")
        
        sOptionYP = input("Choose an option (1-6): ")
        if sOptionYP == "1":
            fBalanceYP = Deposit(fBalanceYP, lstHistoryYP)
        elif sOptionYP == "2":
            fBalanceYP = Withdraw(fBalanceYP, lstHistoryYP)
        elif sOptionYP == "3":
            CheckBalance(fBalanceYP)
        elif sOptionYP == "4":
            TransactionHistory(lstHistoryYP)
        elif sOptionYP == "5":
            fBalanceYP = InterestApplication(fBalanceYP, lstHistoryYP)
            print("Thank you for using the banking system an Statement Generated. Goodbye!")
        else:
            print("Invalid option. Please enter a number beetween 1 and 6.")


main()













