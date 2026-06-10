# Lambda function is anonymous inline function
# And it is so useful in use of higher order functions like filter(), map(), sum() etc.

# Odd Numbers
odd = list(filter(lambda n : n % 2 ==1, list(range(1, 11))))
print(odd)

# Square
numbers = [1, 2, 3, 4, 5]
square = lambda x: x ** 2
squared_numbers = list(map(square, numbers))
print(squared_numbers)

# Custom Sorting
students = [("Badhon", 80), ("Messi", 95), ("Ronaldo", 90)]
students.sort(key=lambda student: student[1])
print(students)