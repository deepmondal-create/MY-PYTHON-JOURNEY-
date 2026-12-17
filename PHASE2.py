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


#Practice tasks
#• Check whether a number is positive, negative or zero.
#• Check whether a number is even or odd.
#• Print the multiplication table of a number.
#• Calculate the sum of numbers from 1 to n.
#• Count how many vowels appear in a word.
#• Create a number guessing game with a limited number of attempts.
#  Mini-project: Quiz application
#  Create five multiple-choice questions. Store the correct answers, ask the user each question, count the score and display the final result. Start with simple if statements; later improve it using lists and loops.


  # 01. pr. Q.... checking poaitive and negative number or 0 
  
  
num=float(input("What's the number you want to check wheather it is positive or negative ? ----> "))

if num<0:
    print("This Is A Negative Number !")
elif num==0:
    print("This Is 0 Not A Positive Or Negative Number !")
else:
    print("This is a positive number !")
    
# Practice 02. Calculate the sum of numbers 1 to n, where n is given by the user
user_num = int(input("Give the number till that you want to do sum ! ----> "))

total = 0
for i in range(1, user_num + 1):
    total += i

print("Sum of numbers from 1 to", user_num, "is:", total)


#another way is touse the math formula not using loop ---->
print("The Sum of 1 to",user_num,"is:",user_num*(user_num+1)/2)

# Practice 03. Checking If A Number IS Even or odd?
int1=int(input("Give A number TO Check If It Is Even Or Odd?"))
if int1%2==0:
    print("This Is A Even Number !")
else:
    print("This is a Odd Number !")
    
    
# Practice Q. 04. print a multipication table of number n which is given by user !

multip=int(input("Which multipication table you wanna get ? "))
for i in range (1,11,+1):
    print(multip,"×",i,"=",multip*i)
    i+=i 
    

# Practice 05. Count how many vowels appear in a word.
vowel=str(input("What is the word or sentence you want to count the all vowels ? ---->"))
count=0

for ch in vowel.lower():
    if ch in "aeiou":
        count+=1
       
print(count)        


#  Create five multiple-choice questions. Store the correct answers, ask the user each question, count the score and display the final result. Start with simple if statements; later improve it using lists and loops.

questions=[
    {
        "q": "Python mein input kaun sa type return karta hai?",
        "options": ["a) int", "b) str", "c) float", "d) bool"],
        "answer": "b"
    }
]
score=0

for item in questions:
    print(item["q"])
    for opt in item["options"]:
        print(opt)
user_input=input("Your Answer?").lower()
if user_input==item["answer"]:
    print ("Your Answer Is Correct !") 
    score+=1
else:
    print("Your answer is wrong !")
    
    
print("Your Total Score Is:",score)


# so that is the end of phase one see you in next phase !!!
         