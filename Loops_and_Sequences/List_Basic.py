my_list =  ['badhon', 1, ['messi', 10, True], False, 0.56]
# accessing
print(my_list[1])     # 1
print(my_list[2][0])  # messi
print(my_list[-2])    # False
my_list[1] = 'django' # list is mutable
print(my_list)
print(f"Length of my list: {len(my_list)}")
print(my_list[2])

# Creating list
name = 'Badhon'
name_list = list(name)
print(name_list)
print(type(name_list))

# Destructuring
another_list = ['Einstein', 'Jacob', 'Tesla']
name1, name2, name3 = another_list
print(name1, name2, name3)

developer, *rest = my_list
print(developer)
print(rest)

# Slicing 
desserts = ['Cake', 'Cookies', 'Ice Cream', 'Pie', 'Brownies']
sliced_deserts = desserts[1:4]
print(sliced_deserts)
print(desserts)
print(desserts[::2]) # skipping one