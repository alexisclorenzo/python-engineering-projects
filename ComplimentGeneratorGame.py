"""
Topic: Random Compliment Generator

Class: Cornerstone Of Engineering 1

Date:9/22/2026

By:Alexis Carvajal Lorenzo
"""

#Were using this an import called random to generate random numbers 
import random

#this is our numbers between 1 and 176 that will use to print our compliments
min_val=1
max_val=176
increment=1

#This is where our input is as you can see its ask you what is your name 
yourname = input ("what is your name? ")


#This explains that our 
our_compliment= random.randrange(1,176,1)
print(our_compliment)

if our_compliment <58:
    print(yourname + " IS EFFICIENT")
    
if our_compliment >=58 and our_compliment <=116:
    print(yourname +" IS COURAGEOUS")
    
if our_compliment >116:
    print(yourname +" SPECTACULAR")
    
second_number = random.randrange(1, 176, 1)
third_number = random.randrange(1, 176, 1)

if second_number + third_number >= our_compliment + second_number or third_number>=115:
    print(yourname+ " IS UNBOTHERED ")
else:
    print(yourname+" IS SPARKLING")
    
if our_compliment >30 and our_compliment == third_number:
    print(" IS A BEAVER")

elif our_compliment<30 and our_compliment==third_number:
    print(" IS A PIRATE")
else:
    print(yourname+" IS A LEGEND")
    
    
print("Thank you for Testing!")