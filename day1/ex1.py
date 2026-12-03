# Exercise 1. Arithmetic Product and Conditional Logic
# Practice problem: Write a Python function that accepts two integer numbers. If the product of the two numbers is less than or equal to 1000, return their product; otherwise, return their sum.
# Exercise Purpose: Learn basic control flow and the use of if-else statements. Understand how code decisions change output based on a mathematical threshold.

def calc(x, y): 
    if x * y <= 1000:
        return x * y
    else:
        return x + y
    
print(calc(40,30))