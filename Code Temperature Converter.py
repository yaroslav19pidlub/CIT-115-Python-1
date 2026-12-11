#Name: Yaroslav Pidlubnyi
#Assignment: Temp Converter
#Reflection:I liked to see how's imagine equivalent converter can work for temperature.
#           It was tricky for me to use a Hungarian notation with my initials on this code.
#           I used if, elif, else beacause i think i need 3 district paths: invalid scale inputs, Celsius convertion and Fahrenheit conversion.
#Share 3 things you learned on this assignment:
#           1.How to apply conditional logic to control progtam flow.
#           2.Perform mathematical calculations accurately.
#           3.Using Hungarian notations and personal initials.


#Input

print("Yaroslav Pidlubnyi's Temp converter")

fTempYP = float(input("Enter Temperature:"))
sScaleYP = input("Is the Temp F or f for Fahrenheit or C or c for Celsius?:")

#Validation and Convesion and output

if sScaleYP != "F" and sScaleYP != "C":
       print("Enter a F or C")
elif sScaleYP == "F":
    if fTempYP > 212:
       print("Temp can not be > 212")
    else:
       fCelsiusYP = (5.0/9.0) * (fTempYP - 32)
       print(f"The Celsius equivalent is: {fCelsiusYP:.1f}")
elif sScaleYP == "C":
    if fTempYP >100:
       print("Temp can not be > 100")
    else:
        fFahrenheitYP = ((9.0/5.0) * fTempYP) + 32
        print(f"The Fahrenheit equivalent is: {fFahrenheitYP:.1f}")
