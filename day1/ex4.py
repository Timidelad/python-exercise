# Exercise 4. String Slicing and Substring Removal

# Practice Problem: Write a function to remove characters from a string starting from index 0 up to n and return a new string.

# Exercise Purpose: This exercise demonstrates how to truncate data strings, a common data-cleaning task.
# word = "timi"
# print(word[1:])
def remove_chars(word, number):
    result = word[number:]
    return result

print(remove_chars("pynative", 2))