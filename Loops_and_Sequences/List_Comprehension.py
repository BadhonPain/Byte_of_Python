# Sorting out even numbers in a range
even_numbers = [i for i in range(1, 11) if i%2 ==0 ]
print(even_numbers)
'''
Naive Way: 
even_numbers = []
for i in range(1, 11):
    if i%2 ==0:
        even_numbers.append(i)
print(even_numbers)

'''
# marking as Even and Odd
numbers = [(i,'Odd') if i %2==1 else (i,'Even') for i in range(1, 11)]
print(numbers)

# Squaring every element
numbers = [1, 2, 3, 4]
squared_numbers = [num**2 for num in numbers]
print(squared_numbers)

# Use list comprehension to generate the squares of all odd numbers from 1 to 10.
odd_squared = [num**2 for num in range(1, 11) if num%2 ==1]
print(odd_squared)

# Uppercase
names = ["badhon", "messi", "ronaldo"]
names = [name.upper() for name in names]
print(names)

# Flatten the matrix to a single list
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
matrix_list = [i for mat in matrix for i in mat]
print(matrix_list)

# Generate all coordinate pairs between 0-2: [(0,0), (0,1), (0,2), (1,0)....]
pairs = [(x, y) for x in range(3) for y in range(3)]
print(pairs)

'''
nums = list(range(1, 21))
Create: 
["Fizz" if divisible by 3,
 "Buzz" if divisible by 5,
 "FizzBuzz" if divisible by both,
 otherwise the number itself]
'''
nums = list(range(1, 21))
new_nums = ['FizBuzz' if i%15 ==0  else 'Fizz' if i%5 ==0 else 'Buzz' if i%3 ==0 else i  for i in nums]
print(new_nums)

