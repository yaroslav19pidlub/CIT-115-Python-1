#Code Inter Planetary Weights
#   My name is Yaroslav Pidlubnyi
#Reflection:Share what you liked about this Assignment?
#           I liked how to calculate custom values for every planet in Inter planetary.
#           Share what you struggled with?
#           It was tricky to perfectly calculate the weight of every planet.
#           Share exactly three things you learned on this assignment?
#       1.How to use data type prefixes(s and f) for variable naming conventions.
#       2.Was interested how to use mathematical multipliers based on planetary gravity coefficients.
#       3.Also i've tried the way of Python f-string Sructure for Planetary Weights in my own code.

#Named Constant
fMERCURY = .38
fVENUS = .91
fMOON = .165
fMARS = .38
fJUPITER = 2.34
fSATURN = .93
fURANUS = .92
fNEPTUNE = 1.12
fPLUTO = .066

#Input
sNameYP = input("Input name: ")

#Convert
fWeightYP = float( input(f"{sNameYP} what is your weight: ") )

#Compute
fWeightMercuryYP = fWeightYP * fMERCURY
fWeightVenusYP = fWeightYP * fVENUS
fWeightMoonYP = fWeightYP * fMOON
fWeightMarsYP = fWeightYP * fMARS
fWeightJupiterYP = fWeightYP * fJUPITER
fWeightSaturnYP = fWeightYP * fSATURN
fWeightUranusYP = fWeightYP * fURANUS
fWeightNeptuneYP = fWeightYP * fNEPTUNE
fWeightPlutoYP = fWeightYP * fPLUTO

#Output
print(f"{sNameYP} Here is your weights on our Solar System's planets: ")
print(f'{"Weight on Mercury:":25s} is {fWeightMercuryYP:10.2f}lb')
print(f'{"Weight on Venus:":25s} is {fWeightVenusYP:10,.2f}lb')
print(f'{"Weight on Moon:":25s} is {fWeightMoonYP:10,.2f}lb')
print(f'{"Weight on Mars:":25s} is {fWeightMarsYP:10,.2f}lb')
print(f'{"Weight on Jupiter:":25s} is {fWeightJupiterYP:10,.2f}lb')
print(f'{"Weight on Saturn:":25s} is {fWeightSaturnYP:10,.2f}lb')
print(f'{"Weight on Uranus:":25s} is {fWeightUranusYP:10,.2f}lb')
print(f'{"Weight on Neptune:":25s} is {fWeightNeptuneYP:10,.2f}lb')
print(f'{"Weight on Pluto:":25s} is {fWeightPlutoYP:10,.2f}lb')
