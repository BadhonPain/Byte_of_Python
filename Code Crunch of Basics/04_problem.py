# Problem :  Write a python program to print the 
# contents of a directory using the os module. 
# Search online for the function which does that.  
# and Label the program written with comments.  
import os

# Specify the directory path
directory = '/Byte_of_Python'

# List all entries in the directory
entries = os.listdir(directory)

# Print the entries
for entry in entries:
    print(entry)
