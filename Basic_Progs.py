# Use shift+enter to run selected script 
# 1. Hello World Program
# This is the simplest program that prints "Hello, World!" to the console.
print("Hello, World!")

# 2. Addition of Two Numbers
# This program adds two numbers and prints the result.
a = 5
b = 3
print("Addition:", a + b)

# 3. Subtraction of Two Numbers
# This program subtracts one number from another and prints the result.
a = 10
b = 4
print("Subtraction:", a - b)

# 4. Multiplication of Two Numbers
# This program multiplies two numbers and prints the result.
a = 6
b = 7
print("Multiplication:", a * b)

# 5. Division of Two Numbers
# This program divides one number by another and prints the result.
a = 15
b = 3
print("Division:", a / b)

# 6. Modulus of Two Numbers
# This program finds the remainder when one number is divided by another.
a = 10
b = 3
print("Modulus:", a % b)

# 7. Exponentiation
# This program raises one number to the power of another.
a = 2
b = 3
print("Exponentiation:", a ** b)

# 8. Floor Division
# This program performs floor division on two numbers.
a = 15
b = 4
print("Floor Division:", a // b)

# 9. Check Even or Odd
# This program checks if a number is even or odd.
num = 7
if num % 2 == 0:
    print(num, "is Even")
else:
    print(num, "is Odd")

# 10. Check Prime Number
# This program checks if a number is prime.
num = 29
is_prime = True
for i in range(2, num):
    if num % i == 0:
        is_prime = False
        break
if is_prime:
    print(num, "is a Prime Number")
else:
    print(num, "is not a Prime Number")

# 11. Factorial of a Number
# This program calculates the factorial of a number.
num = 5
factorial = 1
for i in range(1, num + 1):
    factorial *= i
print("Factorial of", num, "is", factorial)

# 12. Fibonacci Series
# This program prints the Fibonacci series up to n terms.
n = 10
a, b = 0, 1
print("Fibonacci Series:", end=" ")
for _ in range(n):
    print(a, end=" ")
    a, b = b, a + b
print()

# 13. Sum of Digits
# This program calculates the sum of digits of a number.
num = 1234
sum_of_digits = 0
while num > 0:
    sum_of_digits += num % 10
    num //= 10
print("Sum of Digits:", sum_of_digits)

# 14. Reverse a Number
# This program reverses a given number.
num = 1234
reversed_num = 0
while num > 0:
    reversed_num = reversed_num * 10 + num % 10
    num //= 10
print("Reversed Number:", reversed_num)

# 15. Palindrome Number
# This program checks if a number is a palindrome.
num = 121
temp = num
reversed_num = 0
while temp > 0:
    reversed_num = reversed_num * 10 + temp % 10
    temp //= 10
if num == reversed_num:
    print(num, "is a Palindrome")
else:
    print(num, "is not a Palindrome")

# 16. Sum of First N Natural Numbers
# This program calculates the sum of the first n natural numbers.
n = 10
sum_natural = n * (n + 1) // 2
print("Sum of First", n, "Natural Numbers:", sum_natural)

# 17. Armstrong Number
# This program checks if a number is an Armstrong number.
num = 153
sum_of_cubes = sum(int(digit) ** 3 for digit in str(num))
if num == sum_of_cubes:
    print(num, "is an Armstrong Number")
else:
    print(num, "is not an Armstrong Number")

# 18. Swap Two Numbers
# This program swaps the values of two variables.
a = 5
b = 10
a, b = b, a
print("Swapped Values: a =", a, ", b =", b)

# 19. Find Largest of Three Numbers
# This program finds the largest of three numbers.
a = 10
b = 15
c = 5
largest = max(a, b, c)
print("Largest Number:", largest)

# 20. Count Vowels in a String
# This program counts the number of vowels in a string.
string = "Hello World"
vowels = "aeiouAEIOU"
count = sum(1 for char in string if char in vowels)
print("Number of Vowels:", count)

# 21. Reverse a String
# This program reverses a given string.
string = "Hello"
reversed_string = string[::-1]
print("Reversed String:", reversed_string)

# 22. Palindrome String
# This program checks if a string is a palindrome.
string = "madam"
if string == string[::-1]:
    print(string, "is a Palindrome")
else:
    print(string, "is not a Palindrome")

# 23. Count Characters in a String
# This program counts the number of characters in a string.
string = "Hello World"
count = len(string)
print("Number of Characters:", count)

# 24. Count Words in a String
# This program counts the number of words in a string.
string = "Hello World"
words = string.split()
count = len(words)
print("Number of Words:", count)

# 25. Convert String to Uppercase
# This program converts a string to uppercase.
string = "hello"
uppercase_string = string.upper()
print("Uppercase String:", uppercase_string)

# 26. Convert String to Lowercase
# This program converts a string to lowercase.
string = "HELLO"
lowercase_string = string.lower()
print("Lowercase String:", lowercase_string)

# 27. Find Length of a String
# This program finds the length of a string.
string = "Hello"
length = len(string)
print("Length of String:", length)

# 28. Replace Substring in a String
# This program replaces a substring in a string with another substring.
string = "Hello World"
new_string = string.replace("World", "Python")
print("Replaced String:", new_string)

# 29. Check Substring in a String
# This program checks if a substring is present in a string.
string = "Hello World"
substring = "World"
if substring in string:
    print(substring, "is present in the string")
else:
    print(substring, "is not present in the string")

# 30. Concatenate Two Strings
# This program concatenates two strings.
# Use shift+enter to run selected script 
string1 = "Hello"
string2 = "World"
concatenated_string = string1 + " " + string2
print("Concatenated String:", concatenated_string)

