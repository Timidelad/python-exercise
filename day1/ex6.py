# Exercise 6. Calculating Factorial with a Loop

# Practice Problem: Write a program that calculates the factorial of a given number (e.g., 5!) using a for loop.

# Exercise Purpose: This exercise explores “Mathematical Accumulation.” A factorial (e.g., 5! = 5*4*3*2*1) requires you to maintain a running product across multiple iterations, which is a core pattern in scientific computing.
def factorial(number):
    value = 1
    for x in range(number,0,-1):
        value *= x
    return value

print(factorial(5))

# pynative solution
num = 5
factorial = 1

# Loop from 1 to num (inclusive)
for i in range(1, num + 1):
    factorial = factorial * i

print(f"The factorial of {num} is {factorial}")