import random
def roll_dice():
    dice=[1,2,3,4,5,6]
    result=random.choice(dice)
    pro=dice.count(6)/len(dice)
    print(f"probability of getting a six everytime a dice is rolled : {pro}")

    if result=='6':
        print("You rolled 6")

    else:
        print("You didn't roll 6")
res=roll_dice()
print(res)