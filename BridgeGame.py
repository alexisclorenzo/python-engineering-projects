"""

Loading Bridge Game

BY: Alexis Carvajal Lorenzo
Date: 10/6/2026
"""
import random

min_kip = 10
max_kip = 50
increment = 5 


print("Welcome to the bridge game, dont let your bridge die")

bridge=random.randrange(10,50)
print("your bridge has a random weight add or check if its correct or else it will die")
choice = input ( "do you wanna add more weight ")
while choice == "yes": # so we dont use alot of if statements 
    bridge = bridge + increment
    choice= input("do you wanna add more? ")
    print("We ADDED more weight")
    if bridge >50:
        print("you lost, your bridge fall")
        break #stop the loop
if choice == ("check"):
    print ("checking bridge")
    if bridge <50:
        print("you win, you made it")
"""
if choice == ("check"):
    print ("checking bridge")
    if bridge <50:
        print("you win")
"""
