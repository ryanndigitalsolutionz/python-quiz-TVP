'''
A Python program that creates a list by concatenating a given list with a range from 1 to n.
["p", "q"]
n = 5
'''

def link_with_range(variable_list, n):
    result = []
    for i in range(1, n + 1):
        for item in variable_list:
            result.append(f"{item}{i}")
    return result

variable_list = ['p', 'q']
n = 5
output = link_with_range(variable_list, n)
print(output)