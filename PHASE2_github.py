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



# Let's practice Nested Loopssss------>

for row in range(3):
    for column in range(3):
        print("*", end=" ")
    print()
    
#2. How Does It Work?
#1. The outer loop starts its first iteration.
#2. The inner loop executes completely.
#3. After the inner loop finishes, the outer loop moves to its next iteration.
#4. The inner loop runs again from the beginning.
#5. This process continues until the outer loop finishes.



    
for row in range(0, 6):
    for column in range(row):
        print("*", end=" ")
    print()
    
    
n = 5

for row in range(1, n + 1):
    for space in range(n - row):
        print(" ", end="")

    for column in range(2 * row - 1):
        print("*", end="")

    print()
    
#Explanation:
#There are two inner loops:
#1. Space Loop: Prints spaces before the stars to align the pyramid.
#2. Star Loop: Prints an odd number of stars in each row.
#Row	Spaces	Stars
#1	4	1
#2	3	3
#3	2	5
#4	1	7
#5	0	9


#Remember:
#- Outer loop → Controls rows.
#- First inner loop → Controls spaces.
#- Second inner loop → Controls stars.
#Logic: Every new row has one less space and two more stars.