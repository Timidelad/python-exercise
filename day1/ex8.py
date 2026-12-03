# Exercise 8. String Reversal

# Practice Problem: Write a program that takes a string and reverses it (e.g., “Python” becomes “nohtyP”).

# Exercise Purpose: This exercise demonstrates “Sequence Slicing.” Strings in Python are sequences, and mastering the slicing syntax is a powerful shortcut for data manipulation that would take 5-10 lines of code in other languages.

# for x in range(7, -1, -1):
#     print(x)

def reverse(word):
    word_length = len(word)

    reversed_text = ""
    for x in range(word_length -1, -1, -1):
        reversed_text += word[x]
    return reversed_text

print(reverse("python"))

# pynative solution
text = "Python"

# Reversing using slicing
reversed_text = text[::-1]

print(f"Original: {text}")
print(f"Reversed: {reversed_text}")