# in phqse we are going  to make string related questions 
message= " I am a boy "

print(message.lower())
print(message.upper())
print(message.replace("boy","gay"))
print(len(message))

name="DEEP"
score=95
print(f"{name} scored  {score}in the exam")
#It is used to insert variables and expressions directly inside a string using curly braces {}.
name = "Asha"
score = 92
print(f"{name} scored {score} marks.")

#let's dive into lists and tuples----->

subjects=["Math","Physics","Chemistry"]
subjects.append("computer application")
print(subjects)
print(subjects[0])

subjects.extend(["biology","history"])
print(subjects)

#extend() is used to add multiple elements from another


#insert() is used to add an element at a specific position.
subjects.insert(2,"geography")
print(subjects)

#remove() deletes the first occurrence of a specified value.
#remove() removes an element by VALUE, not by index.

numbers = [10, 20, 30, 40, 50]
numbers.remove(30)
print(numbers)

# 4. pop()

# STATEMENT:
# pop() removes an element from a list and returns it.
# If no index is specified, it removes the last element.

# SYNTAX:
# list.pop(index)

# EXAMPLE:
numbers = [10, 20, 30, 40, 50]
numbers.pop(2)
print(numbers)

# OUTPUT:
# [10, 20, 40, 50]


# 5. sort()

# STATEMENT:
# sort() arranges list elements in ascending order by default.

# SYNTAX:
# list.sort()

# EXAMPLE:
numbers = [50, 10, 40, 20, 30]
numbers.sort()
print(numbers)

# OUTPUT:
# [10, 20, 30, 40, 50]


# 6. reverse()

# STATEMENT:
# reverse() reverses the existing order of list elements.

# SYNTAX:
# list.reverse()

# EXAMPLE:
numbers = [10, 20, 30, 40, 50]
numbers.reverse()
print(numbers)

# OUTPUT:
# [50, 40, 30, 20, 10]


# 7. LIST SLICING

# STATEMENT:
# Slicing is used to extract a specific portion of a list.

# SYNTAX:
# list[start : stop : step]

# EXAMPLE:
numbers = [10, 20, 30, 40, 50, 60]
print(numbers[1:4])

# OUTPUT:
# [20, 30, 40]

# start = Starting index (included)
# stop  = Ending index (excluded)
# step  = Number of positions to jump

# ADDITIONAL EXAMPLES:

print(numbers[:3])    # [10, 20, 30]
print(numbers[2:])    # [30, 40, 50, 60]
print(numbers[::2])   # [10, 30, 50]
print(numbers[::-1])  # [60, 50, 40, 30, 20, 10]

#A tuple is an ordered collection that cannot be changed after creation.
cordinates= (10,20)
print(cordinates[0])
#  if we try to change it is not possible 
#print(cordinates.replace(10,20))  #AttributeError: 'tuple' object has no attribute 'replace'

# sets ;; duplicate values are removed 
sets={1,1,2,2,2,3,3,3,3,4,5,5,6,}
print(sets)   ## duplicate values are removed

dictionaries={"name":"Deep","Score":92}
print(dictionaries["name"])
dictionaries["grade"]="A"

print(dictionaries["grade"])
print(dictionaries["name"])
print(dictionaries["Score"])
print(dictionaries)
#A dictionary stores key-value pairs. Learn keys(), values(), items(), get(), update() and safe key access


# Comprehensions
squares = [number ** 2 for number in range(1, 6)]
print(squares)

# Practice tasks
#• Count the frequency of each character in a sentence.
#• Remove duplicate items from a list.
#• Find the largest and smallest number in a list.
#• Store student names and marks in a dictionary.

#01. Count the frequency of each character in a sentence.

text= "I am learning python from beginning"

frequency={}
for char in text:
    if char in frequency:
        frequency[char] +=1
    else:
        frequency[char]=1
        
print(frequency)

# 02. • Remove duplicate items from a list.

my_list=[1,2,3,4,4,5,5,6,4,6,4,4,4,4,4,4,5,4,7,4,4,4,4,4,1,6,7]

new_list=list(set(my_list))
print(new_list)

#another method _____
 
my_list=[1,2,3,4,4,5,5,6,4,6,4,4,4,4,4,4,5,4,7,4,4,4,4,4,1,6,7]
new_list2=[]

for item in my_list:
    if item not in new_list2:
        new_list2.append(item)
        
        
        
print(new_list2)

