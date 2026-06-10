# range(start, stop, step)
for num in range(3):          # here 3 is stop (exclusive)
    print(num)

for num in range(1, 5):       # 1 is start(inclusive) & 3 is stop(exclusive)
    print(num)

for num in range(2, 11, 2):   # last 2 is step
    print(num)                # printing even numbers between 1-10

for num in range(40, 0, -10): # -ve step also possible to print in reverse order
    print(num)

numbers = list(range(2, 11, 2))
print(numbers)                # [2, 4, 6, 8, 10]

numbers = tuple(range(2, 11, 2))
print(numbers)                # (2, 4, 6, 8, 10)