#first code  we all should learn 

#print is a reserved keyword that is used to print something in terminal or in output its is the first that we all learn in python and we all coders should run hello world at first and print it in our terminal or output section .
print("hello world !")
print ("my python journey starts today . ")


#print and comment are the first things we learn in python programming language .
print("Hello ! I am Deep")

#This is a comment . comment is used for explain or write down something but it's not a part of code it is not executable . It is written by using hashtags at first .  
print(5+6)
#This is a comment and not executable



# variable is like container for data . we can store data in variable and use it later in our program . Just learn it's a container where we reserve our data like the below -------->
studentName="Poulami"
age=17
score =95; # here are two data types so we can separte it into two lines aur can separate it by semi-colon.
print(studentName,age,score,"%") # variables when printing must be separated by commas neither it will give error...


# Now let's go towards data types .... there are so many kinds of data and those are 01. String(" A to Z" all and everything also numbers are treated as string when it is under  double or single cotations "" or '' let's check out ) 
#STRING -----> str is a reserved keyword that is used to certainly denote it is a string 
str1="hello world"
str2="P"
str3="123"
str4="456@#$%^"
print(str1)
print(str2)
print(str3)
print(str4)

print(str3+str4)

# string doesn't consider what it is in the cotations is it number or words or letters or special character it simply treat all as nothing but string !!! 

# 2nd data type is integer .. That is whole numbers not decimel numbers only whole numbers . like 123456..... and also 0 include and we do not write it into cotations it's free and independent adn we can do all calculations and everything what we actually do in notebooks also can do too big calculatins .... 
#INTEGER ------>  int is a reserved keyword that is used to certainly denote it is integer values  
int1=123
int2=256
print(int1)
print(int2)
print(int1+int2)
print(int1-int2)
print(int1*int2)
print(int1/int2)

# and  many other operations we can do via int but we will learn in next some chapters.........

# 3rd data type is float it is like int but not int .... if in int we write 3 as 3 here we will write 3 as 3.00 or 3.0 actually float is decimel numbers like 3.14 , 5.12, .........  
#FLOAT ------> float is denoted by float and it's a reserved keyword .....

float1=3.14
float2=2.50
print(float1)
print(float2)

print(float1+float2)

# Here is a keyword by which we can identify the type of data contains in variable ... we just print type(var) here type define or simply log or print the type of data 
print(type(str1))
print(type(int1))
print(type(float1))

#4th data  type is boolean and it is two types true or false true stands for 1 , on, yes , true val ......  false for 0 , off, false statement ,........
# we will learn deeply in logical operatons 
# another data types are null that means there is a variable  but it is empty or blank and another is undefined that means there is something in the variable but it is undefined or we don't know what is there 

#here we can do type convertion . by using int for integer by str for string and float for float..... see for example
age_txt=input("what is your age?") #input is a resrved keyword by which we can get answ4er or unput of user and it is always string type so we have to convert it into integer by using int() function
age_int=int(age_txt) # here we convert string into integer by using int() function and store it into another variable age_int and now we can do calculations with it
print("your age is ",age_int)
print("Next year you will be ",age_int+1) # here we can do calculations with it because it is integer now not string....
print(type(age_txt)) # here it will print string because input is always string type
print(type(age_int)) # here it will print integer because we converted it into integer by using int() function and stored it into another variable age_int


#------------------------------------------------------------------------------------------------------------------------------------------------------------------------

#OPERATORS-------->
#next topic is arithmatic operations those are +,-,*,/,** and many others.....
number1=20
number2=10
print(number1+number2) # addition
print(number1-number2) # subtraction
print(number1*number2) #multiplication
print(number1/number2) #division 
print(number1**number2) # for to the power of 
print(number1%number2) # to get the remainder after division


#COMPARISON OPERATORS --.

# here we will comapre one value with others == (if it is equal ), "!="(if it is not equal to), ">"(if it is greater than right one ?), "< "(if left value smaller than right one ?) "<="(if left value smaller or equal to right one ?) ">="(if left value greater or equal to right one ?)

print(number1 == number2)  # equal to
print(number1 != number2)  # not equal to
print(number1 > number2)   # greater than
print(number1 < number2)   # smaller than
print(number1 <= number2)  # smaller or equal to
print(number1 >= number2)  # greater or equal to    


#next we will learn "and", "or", and "not" logical operators
age=int(input("What is your age ")) # by using this line we are collecting data from user and storing it on age variable and on it we will learn how actually license making works------>
has_license=True 
if age>=18 and has_license : 
    print(" you Can drive !")
    
else: 
    print("You can't drive ! 17")
    
    
# conditionals are used to check the condition and if it is true then it will execute the code inside if block and if it is false then it will execute the code inside else block . we can also use elif for multiple conditions but we will learn in next chapters .....

# or operator is used to check if any one of the condition is true then it will execute the code inside if block and if both conditions are false then it will execute the code inside else block . we can also use elif for multiple conditions but we will learn in next chapters .....

day=input("what is today ? ")
if day=="sunday" or day=="saturday":
    print("It's weekend !") 
    
#not operator is used to check if the condition is false then it will execute the code inside if block and if the condition is true then it will execute the code inside else block . we can also use elif for multiple conditions but we will learn in next chapters .....

is_raining=False
if not is_raining:
    print("It's not raining !")
    
    
# so here we ended our first chapter of python programming language and we will learn more in next chapters and we will learn how to make a program and how to make a project in python programming language .
#at last let's make a small project of calculator by using all the above things we learned in this chapter and we will make a simple calculator that can do addition, subtraction, multiplication and division of two numbers .

integer1=int(input("Enter first number : "))
what_operation=input("what operation you want to perform ? (+,-,*,/) : ")
integer2=int(input("Enter second number : "))

if what_operation=="+":
    print("The result is : ",integer1+integer2)
elif what_operation=="-":
    print("The result is : ",integer1-integer2)
elif what_operation=="*":
    print("The result is : ",integer1*integer2)
elif what_operation=="/":
    print("The result is : ",integer1/integer2)
    
    # here if we want to make a calculator that can do addition, subtraction, multiplication and division of two numbers then we can use if-elif-else statement to check which operation user wants to perform and then we can perform that operation and print the result .
    
    # it was my first phase of python programming language and we will learn more in next chapters and we will learn how to make a program and how to make a project in python programming language . -- I am Deep and I am a python programmer and I will learn more in next chapters and we will learn how to make a program and how to make a project in python programming language . (Matrix)
    
    
    