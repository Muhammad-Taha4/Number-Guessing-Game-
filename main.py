import random

computer = random.choice([-1 , 0 , 1])
youstr = input("Enter Your Choice (s for Snake, w for Water, g for Gun): ")
youdic={"s":1 , "w":-1 , "g":0}
reversedic = {1:"snake" , -1:"Water" , 0 : "Gun" }
you=youdic[youstr]
print(f"You Chose {reversedic[you]}\nComputer Chose {reversedic[computer]}  ")

if (computer==you):
    print("Draw")

else:

    if (computer ==-1 and you == 1 ):
        print("You win!")

    elif (computer ==-1 and you == 0 ):
        print("You lose")

    elif (computer ==1 and you == -1 ):
        print("You lose")

    elif (computer ==1 and you == 0 ):
        print("You win!")

    elif (computer ==0 and you == -1 ):
        print("You win!")

    elif (computer ==0 and you == -1 ):
        print("You lose")

    else:
        print("Something went wrong!")


