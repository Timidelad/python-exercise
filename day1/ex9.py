# Exercise 9. Vowel Frequency Counter

# Practice Problem: Write a program to count the total number of vowels (a, e, i, o, u) present in a given sentence.

# Exercise Purpose: This exercise introduces “Membership Testing.” By checking if a character belongs to a specific group (the vowels), you learn how to filter data based on categories. This is a fundamental step toward building text-analysis tools or spam filters.

def count_vowel(sentence):
    vowels ="aeiou"
    sum = 0
    for sentence_char in sentence.lower():
        for vowel_char in vowels:
            if vowel_char in sentence_char:
                sum += 1

    return sum

print(count_vowel("hello, i Aam comimg"))

# pynative solution
sentence = "Learning Python is fun!"
vowels = "aeiou"
count = 0

# Convert to lowercase to handle 'A' and 'a' equally
for char in sentence.lower():
    if char in vowels:
        count += 1

print(f"Number of vowels: {count}")