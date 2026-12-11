#Name: Yaroslav Pidlubnyi
#Assignment: Real Estate with Lists
#Reflection: I liked to use lists with loops and format numbers as currency.
#           Struggled with writing median logic without statistics module.
#           Lists store multiple values in one variable, and you can add and sort items inside it.
#           I could use a list in a previous project to store item prices and the total cost.




#Input main function to collect sales data

def getFloatInput(sPromptYP):
    while True:
        try:
            fValueYP = float(input(sPromptYP))
            if fValueYP <=0:
                print ("Input a number that is greater than 0.")
            else:
                return fValueYP
        except ValueError:
            print("Input a number that is greater than 0.")


def getMedian(lstValuesYP):
    iCountYP = len(lstValuesYP)
    iMidIndexYP = iCountYP // 2

    if iCountYP % 2 == 1:
        fMedianYP = float(lstValuesYP[iMidIndexYP])
    else:
        fMedianYP = (lstValuesYP[iMidIndexYP - 1] + lstValuesYP[iMidIndexYP]) / 2.0
    return fMedianYP
#Input Functions using lists

def main():
    lstSalesYP = []
    sContinueYP = "Y"
    while sContinueYP.upper() == "Y":
        fSalesPriceYP = getFloatInput("Enter property sales value: ")
        lstSalesYP.append(fSalesPriceYP)
        while True:
            sContinueYP = input("Enter another value Y or N: ")
            if sContinueYP in ("Y", "y", "N" , "n"):
                break

    lstSalesYP.sort()

    for iIndexYP in range(len(lstSalesYP)):
        sLabelYP = f"Property {iIndexYP + 1}"
        print(f"{sLabelYP:<11}${lstSalesYP[iIndexYP]:14,.2f}")
#Calculate minimum, maximum, total,ArithmeticError average,median and commission
    fMinYP = min(lstSalesYP)
    fMaxYP = max(lstSalesYP)
    fTotalYP = sum(lstSalesYP)
    fAverageYP = fTotalYP / len(lstSalesYP)
    fMedianYP = getMedian(lstSalesYP)
    fCommissionYP = fTotalYP * 0.03

#Output

    print(f"{'Minimum:':<11}${fMinYP:14,.2f}")
    print(f"{'Maximum:':<11}${fMaxYP:14,.2f}")
    print(f"{'Total:':<11}${fTotalYP:14,.2f}")
    print(f"{'Average:':<11}${fAverageYP:14,.2f}")
    print(f"{'Median:':<11}${fMedianYP:14,.2f}")
    print(f"{'Commission:':<11}${fCommissionYP:14,.2f}")

main()
