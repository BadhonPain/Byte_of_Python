langs = ('JavaScript', 'Python', 'C++', 'Php', 'Haskell', 'Java')
# immutability
# langs[2] = 'Rust'  : TypeError
# del langs[2]       : TypeError
print(langs)

# accessing
print(langs[2])   # C++
print(langs[-3])  # Php
# print(langs[8]) # IndexError

# creation
name = "Badhon"
tuple_name = tuple(name)
print(tuple_name)
print(type(tuple_name))

# Destructuring
developer = ('Badhon', 87, 'Rust Developer')
name, *rest = developer
print(name) 
print(rest) 


# Slicing
desserts = ('cake', 'pie', 'cookies', 'ice cream')
desserts[1:3]