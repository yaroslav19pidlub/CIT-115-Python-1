import time

def TypeLikeAHuman(sText, delay=0.05):
    for sChar in sText:
        print(sChar, end='', flush=True) # end='' means there is no new line
                                         # flush=True means send the character
                                         #       immediately and not buffered
        time.sleep(delay)
    print()  # for new line

def main():

    TypeLikeAHuman("Welcome to Python Functions with Prof. C.")
    TypeLikeAHuman("Hope you love it!", .5 )

main()
