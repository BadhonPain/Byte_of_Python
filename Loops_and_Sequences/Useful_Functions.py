# filter(function, sequence) : filtering function based on condition
# Check palindrome
words = ['tree', 'eye', 'madamimadam', 'river', 'nayan', 'sun']
def is_palindrome(word):
    return word == word[::-1]

palindrome_words = list(filter(is_palindrome, words))
print(palindrome_words)  


# map(function, sequence) : transformation function
# Celsius to farenheit
celsius = [-40, 0, 10, 20, 30, 40]
def to_fahrenheit(temp):
    return (temp * 9/5) + 32

fahrenheit = list(map(to_fahrenheit, celsius))
print(fahrenheit)


# sum(sequence, start=initial value of summation)
# To calculate sum
print(sum(celsius))             # 60
print(sum(celsius, start=45))   # 105