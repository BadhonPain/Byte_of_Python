# for loop on  list
langs = ('JavaScript','Haskell', 'C++', 'Php', 'Python', 'Java')
for lang in langs:
    print(lang)

# for loop on string
for char in 'Badhon':
    print(char)

# Nested for loop
categories = ['Fruit', 'Vegetable']
foods = ['Apple', 'Carrot', 'Banana']
for category in categories:
    for food in foods:
        print(category, food)

# Smarter way
colors = ['white','gray','black']
sizes = ['S','M','L']
for tshirts in (f'{color}, {size}' for color in colors for size in sizes):
    print(tshirts)
                

# while loop
secret_number = 3
guess = 0

while guess != secret_number:
    guess = int(input('Guess the number (1-5): '))
    if guess != secret_number:
        print('Wrong! Try again.')

print('You got it!')


# break statement
names = ['Badhon', 'Jack', 'Hill', 'Musk']
for developer in names:
    if developer == 'Hill':
        break
    print(developer)


# continue statement
for developer in names:
    if developer == 'Hill':
        continue
    print(developer)

