#Yaroslav Pidlubnyi
#Assignment:   Grade Analyzer
#Reflection:By doing this code i liked to see how Grade points work by using if elif else statemnents.
#           I got stuggled on place with Drop input by doing Letters Grade for each Number.
#           I used 3 simple if statenents to find the lowest value, and then subtracted it from the grand total before calculating the final average.
#3 things i learned on this assignment:
#           1:How to compare variables step by step.
#           2.How to write clean code with strtict limitations.
#           3.Also that simple if can solve a tricky problems.

#Prompt use for input and convert

sSubjectYP = input("Name of person that we are calculation the grades for:")

iTest1YP = float(input("Test 1: "))
iTest2YP = float(input("Test 2: "))
iTest3YP = float(input("Test 3: "))
iTest4YP = float(input("Test 4: "))
sDropYP = input("Do you wish to drop the lowest grade('Y' for yes and 'N' for no):")

#Use if statement
if iTest1YP < 0 or iTest2YP < 0 or iTest3YP < 0 or iTest4YP < 0:
    print("Test scores mest be greater than 0")
    exit()

if iTest1YP <= iTest2YP and iTest1YP <= iTest3YP and iTest1YP <= iTest4YP:
    fLowestYP = iTest1YP
elif iTest2YP <= iTest1YP and iTest2YP <= iTest3YP and iTest2YP <= iTest4YP:
    fLowestYP = iTest2YP
elif iTest3YP <= iTest1YP and iTest3YP <= iTest2YP and iTest3YP <= iTest4YP:
    fLowestYP = iTest3YP
else:
    fLowestYP = iTest4YP

if sDropYP == "Y":
    iNumberofTests = 3
elif sDropYP == "N":
    iNumberofTests = 4
    fLowestYP = 0
else:
    print("You must enter a Y or y or N or n")
    exit()

#Output

fAverageYP = (iTest1YP + iTest2YP + iTest3YP + iTest4YP - fLowestYP) / iNumberofTests
print(f"{sSubjectYP}, test average is {fAverageYP:.1f}")

if fAverageYP >=  97.0:
    print("Letter grade for the test is: A+")
elif fAverageYP >= 94.0:
    print("Letter grade for the test is: A")
elif fAverageYP >= 90.0:
    print("Letter grade for the test is: A-")
elif fAverageYP >= 87.0:
    print("Letter grade for the test is: B+")
elif fAverageYP >= 84.0:
    print("Lerrer grade for the test is: B")
elif fAverageYP >= 80.0:
    print("Letter grade for the test is: B-")
elif fAverageYP >= 77.0:
    print("Letter grade for the test is: C+")
elif fAverageYP >= 74.0:
    print("Letter grade for the test is: C")
elif fAverageYP >= 70.0:
    print("Letter grade for the test is: C-")
elif fAverageYP >= 67.0:
    print("Letter grade for the test is: B+")
elif fAverageYP >= 64.0:
    print("Letter grade for the test is: B")
elif fAverageYP >= 60.0:
    print("Letter grade for the test is: B-")
elif fAverageYP <= 59.9:
    print("Letter grade for the test is: F")
