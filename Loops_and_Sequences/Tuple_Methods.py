# count(element) : returns how many times the element appears in the tuple
langs = ('JavaScript','Haskell', 'C++', 'Php', 'Php', 'Python', 'C++', 'Php', 'Haskell', 'Java')
print(f"'Php' appears {langs.count('Php')} times")
print(f"'C' appears {langs.count('C')} times")


# index(element, whereToStart, whereToEnd) 
print(f"The index of 'Python' is {langs.index('Python')}")
# print(f"The index of 'Kotlin' is {langs.index('Kotlin')}")             # ValueError
print(f"The index of 'Haskell' is {langs.index('Haskell')}")             # 1
print(f"The index of 'Haskell'(last) is {langs.index('Haskell', 2)}")    # 8
print(f"The index of 'Php'(intermediate) is {langs.index('Php', 4, 7)}") # 4

# sorted(sequence)
sorted_tuple = sorted(langs)                             # sorts lexicographically
print(sorted_tuple)
lenWiseSorted = sorted(langs, key=len)                   # sorts lengthwise
print(lenWiseSorted)
numbers = (2, 4, 1, 6, 7, 2, 10, 23, 5, 9)
sorted_numbers = sorted(numbers)                         # sorted in ascending order
reverse_sorted_numbers = sorted(numbers, reverse=True)   # sorted in descending order
print(reverse_sorted_numbers)



