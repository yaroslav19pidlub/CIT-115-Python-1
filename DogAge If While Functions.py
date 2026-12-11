# Dog Age Calculator with While and If Logic...

# When we first wrote the Dog Age Calculator it was to gain
# practice using Python's functions: input(), int(), float()
# format() and arithmetic operators.

# Now we will enhance the initial Dog Age to include loop to keep
# Calculating Dog Ages until the user enters a negative number.

# NEW: Add a function to calculate the dog human equivalent.

# More accurate Calculations:
# 1. The first year of a dog's age is actually equal to 12 human years
# 2. Every years after the first year is 7.3 years.

# For example:
# A dog that is .5 (6 months old) would be 6 = .5 x 12

# A dog that is 13.75 would be 105.075 = (13.75 - 1) * 7.3 + 12

nDOG_FIRST_YEAR  = 12
nDOG_OTHER_FIRST = 7.3

# This getHumanYear() function will take in a dog's age as a parameter
# return the human equivalent:
#  
def getHumanYears(fInDogAge):
   # 1. If the dog is 1 or less use only the first year factor of 12: 
   if fInDogAge <= 1:
      fHumanAgeEquivalent = fInDogAge * nDOG_FIRST_YEAR
   # 2. Else: the dog's age is greater than 1 year so the first year of the
   #    dogs age is equal to 12 months and every year after the first year
   #    equates to 7.3 years:
   else:
      fHumanAgeEquivalent = (fInDogAge - 1) * nDOG_OTHER_FIRST + nDOG_FIRST_YEAR
   
   # Return / Send back the Human Age:
   return fHumanAgeEquivalent

def main():
   #1. Set fAge to 0:
   fAge = 0

   # 2. A while loop to repeat until the users enters a -1:
   while fAge != -1:

      # 2.1. Ask for dog's age.  To end the user must enter -1:
      fAge = float( input("Input your dogs age (enter -1 to end): ") )

      #2.2 Check if the user entered a negative value and if true break out of loop:
      if fAge <= -1:
         break  # break out of the loop now!
      #2.3 Check if the user entered a zero and if true give warning and go to
      #    the top of the loop again:
      elif fAge == 0:
         print("Must enter a positive number or enter -1 to end:")
         continue  # Skip the code below and go to the top of the while loop

      # 2. 4 Call/Execute the getHumanYears()
      fHumanAge = getHumanYears(fAge)

      # 2.5 Output:
      print(f"The human age equivalent formatted for your dog is: {fHumanAge:.1f}")

  
   # 3. Output final program message:
   print("Dog Age with if and while program is complete")

main()



   

