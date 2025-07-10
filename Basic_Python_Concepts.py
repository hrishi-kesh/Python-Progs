# To run selected lines prog please press shift+enter

# Python has two kinds of data types one is statically typed and another is dynamically typed.
# Static typed means the type of the variable is known at compile time.
# Dynamic typed means the type of the variable is known at runtime.

age=22  # Age: 22
print("Age:", age)
print("Type:", type(age))  # Type: <class 'int'>

weight=55.5  # Weight: 55.5
print("Weight:", weight)
print("Type:", type(weight))  # Type: <class 'float'>

x=5+3j  # Complex Number: (5+3j)
print("Complex Number:", x)
print("Type:", type(x))  # Type: <class 'complex'>

is_married=False  # Married: False
print("Married:", is_married)
print("Type:", type(is_married))  # Type: <class 'bool'>

# String in python is array of characters and it is accessed by index.[]
s= 'ABC FOR TECH'  # String: ABC FOR TECH
s1='abc'
print("String:", s)
print("String:", s1)
print("Type:", type(s))  # Type: <class 'str'>
print(s[0])  # A
print(s[11])  # H
print(s[-1])  # H
print(s1[0])  # A
print(s1[2])  # H
print(s1[-1])  # H

s1='This is a famous quote: "I think, therefore I am"'  # String: This is a famous quote: "I think, therefore I am"
print("String:", s1)
s1="This is a famous quote: 'I think, therefore I am'"  # String: This is a famous quote: 'I think, therefore I am'
print("String:", s1)
s1='This is a famous quote: "I think, therefore I\'m"'  # String: This is a famous quote: "I think, therefore I'm"
print("String:", s1)  # If we write I'm then it will give error because of single quote. so we use escape character \ before single quote.

# List is a collection of items which is ordered and changeable(mutable). It allows duplicate members and heterogeneous elements.

lst1=[10, 20, 30, 40, 50]  # List: [10, 20, 30, 40, 50]
print("List:", lst1)
print("Type:", type(lst1))  # Type: <class 'list'>
lst2=[10,99.5,'ABC',True]  # List: [10, 99.5, 'ABC', True]
print("List:", lst2)
print("Type:", type(lst2))  # Type: <class 'list'>
lst2.append(55)  # List: [10, 99.5, 'ABC', True, 55]
print("List:", lst2)
lst2[2]="abc tech"  # List: [10, 99.5, 'abc tech', True, 55]
print("List:", lst2)
lst2.remove("abc tech")  # List: [10, 99.5, True, 55]
print("List:", lst2)
lst2.pop(-1)  # List: [10, 99.5, True]
print("List:", lst2)

# Convert string to list
s="hard rock".split()  # List: ['hard', 'rock']
print("List:", s)
s1="A,B,C,D".split(",")  # List: ['A', 'B', 'C', 'D']
print("List:", s1)


# Tuple is a collection of items which is ordered and unchangeable(immutable). It allows duplicate members and heterogeneous elements.







