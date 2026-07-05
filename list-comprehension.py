# List Comprehension
square_list = [i**2 for i in range(1, 11)]
print("List of Squares:", square_list)

# Set Comprehension
square_set = {i**2 for i in range(1, 11)}
print("Set of Unique Squares:", square_set)

# Dictionary Comprehension
square_dict = {i: i**2 for i in range(1, 11)}
print("Dictionary of Squares:", square_dict)