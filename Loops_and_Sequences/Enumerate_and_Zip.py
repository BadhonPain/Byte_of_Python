# enumerate(sequence, start)
# creates a sequence of tuples where every tuple is like (index, element)

langs = ['JavaScript','Haskell', 'C++', 'Php', 'Python', 'Java']
enum_langs = list(enumerate(langs))    
# [(0, 'JavaScript'), (1, 'Haskell'), (2, 'C++'), (3, 'Php'), (4, 'Python'), (5, 'Java')]
print(enum_langs)
enum_langs = tuple(enumerate(langs, 1))     # start from index 1
# ((1, JavaScript), (2, 'Haskell'), (3, 'C++'), (4, 'Php'), (5, 'Python'), (6, 'Java'))
print(enum_langs)

for index, element in enumerate(langs):     # indexing start from 0
    print(f"At index {index}: {element}")

for index, element in enumerate(langs, 1):  # indexing start from 1
    print(f"At index {index}: {element}")


# zip(sequence_1, sequence_2) : to iterate over multiple iterables in parallel
# combines lists into pairs of elements and returns an iterator of tuples

ids = ['171DX9', '168CZ6', '109OF2', '123ZX2', '987HF4']
employees = ['Cindrella', 'Snow White', 'Gitty', 'Leopie', 'Lluvia']

zipped_list = list(zip(ids, employees))
print(zipped_list)
# [('171DX9', 'Cindrella'), ('168CZ6', 'Snow White'), ('109OF2', 'Gitty'), ('123ZX2', 'Leopie'), ('987HF4', 'Lluvia')]

for id, employee in zip(ids, employees):
    print(f"Id: {id}, Employee: {employee}")