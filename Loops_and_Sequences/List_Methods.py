# append()
numbers = [1, 2, 3, 4, 5]
numbers.append(6)  
print(numbers) 

new_numbers = [7, 8, 9]
numbers.append(new_numbers) 
print(numbers)

# extend()
numbers = [1, 2, 3, 4, 5]
numbers.extend(new_numbers)
print(numbers)

# insert(pos, element)
numbers.insert(3, 87)
print(numbers)

# remove(element) -> removes only the first occurence of the element
numbers.remove(87)
print(numbers)

# pop(index) -> same as remove and returned the element
poped_elem = numbers.pop(3)
print(f"{poped_elem} is removed from numbers.")
print(numbers)

poped_elem = numbers.pop()  # The last element will be poped
print(f"{poped_elem} is removed from numbers.")
print(numbers)

# clear()
numbers.clear()
print(numbers)

# sort()
numbers = [20, 13, 87, 43, 10, 8, 102]
numbers.sort()
print(numbers)

# sorted(sequence) -> it doesn't modify original list and returns a new sorted list
numbers = [20, 13, 87, 43, 10, 8, 102]
sorted_list = sorted(numbers)
print(sorted_list)

# reverse() -> in place reversing
numbers.reverse() 
print(numbers)

# index(element) -> returns the index of the element, if not found throws Value Error
print(numbers.index(43))
print(numbers.index(80)) # Value Error

