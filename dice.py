# This program simulates the rolling of dice.
import random

# Constants for the minimum and maximum random numbers
MIN = 1
MAX = 6

def TypeLikeAHuman(sText, delay=0.05):
    for sChar in sText:
        print(sChar, end='', flush=True) # end='' means there is no new line

def main():
    # Create a variable to control the loop.
    again = 'y'

    # Simulate rolling the dice.
    while again == 'y' or again == 'Y':
        TypeLikeAHuman("Rolling the dice..., .5" )
        print('Their values are:')
        print(random.randint(MIN, MAX))
        print(random.randint(MIN, MAX))

        # Do another roll of the dice?
        again = input('Roll them again? (y = yes): ')


# Call the main function.
main()
