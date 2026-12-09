import random       #it is a library for randomise the event
'''
snake=-1
water=0
gun=1
'''
computer = random.choice([-1,0,1])      #computer randomly picks from [-1,0,1]
Youchoice=input("Enter your choice: ")  #we need to enter the input of our choice (s or w or g)
Youdict={"s":-1, "w":0, "g":1}          #our choosen letter will be converted to -1,0,1
reversedict={-1:"snake", 0:"water", 1:"gun"}  #the converted number will be then converted to words to show the output of what we have choosen 

you=Youdict[Youchoice]   #Look up the player's letter in Youdict to get its matching number

print("You chose", reversedict[you], "\ncomputer chose", reversedict[computer])   #it will print the choice that we have choosen in form of reverse dict(word) and then in next line computer random input will be printed

if (computer == you):                            #these are the if-else conditions
    print("the match is draw")
else:
    if (computer == -1 and you == 1):
        print("You win")
    elif (computer == -1 and you == 0):
        print("computer win")
    elif (computer == 0 and you == -1):
            print("You win")
    elif (computer == 0 and you == 1):
            print("computer win")
    elif (computer == 1 and you == -1):
            print("You win")
    elif (computer == 1 and you == 0):
            print("computer win")
    else:
        print("something went wrong")