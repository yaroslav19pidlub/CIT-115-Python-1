#Name: Yaroslav Pidlubnyi
#Assignment: Paint Estimator
#Reflection: I liked in Assignment to see how Estimates can be going by coding.
#           I got Struggled with follow function by function.
#           A function is a mini-program inside of your code that have a specific job, you write def give it name and write inputs for parameters.
#           1. Use to running same logic multiple times without rewriting code.
#           2. It makes it much easier to find and fix bugs.


#Module import

import math

#Input Validation Function

def getFloatInput(sPrompt):
    fInputYP = -1
    while fInputYP <= 0:
        try:
            fInputYP = float(input(sPrompt))
            if fInputYP <= 0:
                print("Enter a positive number.")
        except ValueError:
            print("Enter valid number. ")
    return fInputYP

#Calculate

def getGallonsOfPaint(fSquareFeetYP,fFeetPerGallonYP):
    return math.ceil(fSquareFeetYP / fFeetPerGallonYP)
def getLaborHours(fLaborHoursPerGallonYP,iTotalGallonsYP):
    return fLaborHoursPerGallonYP * iTotalGallonsYP
def getLaborCost(fLaborHoursYP,fPaintingLaborChargePerHourYP):
    return fLaborHoursYP * fPaintingLaborChargePerHourYP
def getPaintCost(iTotalGallonsYP,fPaintPriceYP):
    return iTotalGallonsYP * fPaintPriceYP
def getSalesTax(sStateJobYP):
    if sStateJobYP == "CT":
        return .06
    elif sStateJobYP == "MA":
        return .0625
    elif sStateJobYP == "ME":
        return .085
    elif sStateJobYP == "NH":
        return 0
    elif sStateJobYP == "RI":
        return .07
    elif sStateJobYP == "VT":
        return .06
    else:
        return 0

#Output

def showCostEstimate(iTotalGallonsYP,fLaborHoursYP,fPaintCostYP,fLaborCostYP,fSalesTaxYP,sLastNameYP):
    fTaxAmountYP = (fPaintCostYP + fLaborCostYP) * fSalesTaxYP
    fTotalCostYP = fPaintCostYP + fLaborCostYP + fTaxAmountYP
    print(f"Gallons of Paint: {iTotalGallonsYP}")
    print(f"Hours of Labor: {fLaborHoursYP:.1f}")
    print(f"Paint charges: ${fPaintCostYP:,.2f}")
    print(f"Labor charges: ${fLaborCostYP:,.2f}")
    print(f"Tax: ${fTaxAmountYP:,.2f}")
    print(f"Total cost: ${fTotalCostYP:,.2f}")

#Output to a file

    sFileNameYP = sLastNameYP + "_PaintJob0output.txt"
    outfileYP = open(sFileNameYP,"w")
    outfileYP.write(f"Gallons of Paint: {iTotalGallonsYP}\n")
    outfileYP.write(f"Hours of Labor: {fLaborHoursYP:.1f}\n")
    outfileYP.write(f"Paint charges: ${fPaintCostYP:,.2f}\n")
    outfileYP.write(f"Labor charges: ${fLaborCostYP:,.2f}\n")
    outfileYP.write(f"Tax: ${fTaxAmountYP:,.2f}\n")
    outfileYP.write(f"Total cost: ${fTotalCostYP:,.2f}\n")
    outfileYP.close()
    print(f"File: {sFileNameYP} was created.")
def main():

    fSquareFeetOfTheWallYP = getFloatInput("Enter wall space in square feet: ")
    fPaintPriceYP = getFloatInput("Enter paint price per gallon: ")
    fFeetPerGallonOfPaintYP = getFloatInput("Enter feet per gallon: ")
    fLaborHoursPerGallonYP = getFloatInput("How many labor hours per gallon: ")
    fPaintingLaborChargePerHourYP = getFloatInput("Labor Charge per hour: ")
    sStateJobYP = str(input("State job is in: "))
    sLastNameYP = str(input("Customer Last Name: "))

#Determine parameters to accomplish the output

    iTotalGallonsYP = getGallonsOfPaint(fSquareFeetOfTheWallYP,fFeetPerGallonOfPaintYP)
    fLaborHoursYP = getLaborHours(fLaborHoursPerGallonYP,iTotalGallonsYP)
    fLaborCostYP = getLaborCost(fLaborHoursYP,fPaintingLaborChargePerHourYP)
    fPaintCostYP = getPaintCost(iTotalGallonsYP,fPaintPriceYP)
    fSalesTaxYP = getSalesTax(sStateJobYP)
    showCostEstimate(iTotalGallonsYP,fLaborHoursYP,fPaintCostYP,fLaborCostYP,fSalesTaxYP,sLastNameYP)
    
main()

