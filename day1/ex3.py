# Exercise 3. String Indexing and Even Slicing

# Practice Problem: Display only those characters which are present at an even index number in given string.

# Exercise Purpose: Understand how data is stored in memory using zero-based indexing. In most languages, the first character is at position 0, the second at 1, and so on. Mastering indexing is vital for data parsing.

# my solution
data = "pynative"
for x in range(len(data)):
    if x % 2 == 0:
        print(data[x])

# solution from pynattive - 1
word1 = "pynative"
even_characters = word1[0::2]
for x in even_characters:
    print(x)

# solution from pynative - 2
word2 = input("enter a word ")
print("original word ", word2)

length = len(word2)

for x in range(0, length-1, 2):
    print(word2[x])