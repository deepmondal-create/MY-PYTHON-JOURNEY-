# so that's our 2nd phase of my python learning now we will learn about conditional statements and those are if elif and else let's goo for some exmaples 
#01     decission loop using if else and elif -----------
# LET'S MAKE A TEMPERATURE SYSTEM --------->
import random # that's how we import any library ..........
temperature=random.randint(-10,50)    #store random numbers between -10 and 50  
print(temperature)
if temperature>30:
    print("It's too hot ! Don't go out in then sun !")  # if this statement goes true then run the left block in here it is print 
elif temperature>20:
    print("It's safe to go out and the temperature is moderate....") # if it statement fails then it runs . we can use multiple elif in one and what and ? um look down ! damn 

else: 
    print(" It's cool outside !!! ") # if all statement fails then it runs !!!!!!!!!!!
    
# 02. for loops----> 
for i in range(0,10): # print numbers from 0 to 9 ! 
    print(i)
    
    
#03.  while loop ---- runs when it is true and when false it break the block of code ! 
user_int=int(input("What is the number of that we wanrt a series ? "))

print(" so your number is",user_int)
number11=0

while user_int>=number11:
    print(number11)
    number11 += 1
    

# TRY TO  UNDERSTAND UPPER CODE !!!!



