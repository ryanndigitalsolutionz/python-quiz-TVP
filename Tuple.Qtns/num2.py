'''
A Python program that removes an empty tuple(s) from a list of tuples.
Sample data: [(), (), ('',), ('a', 'b'), ('a', 'b', 'c'), ('d')]
Expected output: [('',), ('a', 'b'), ('a', 'b', 'c'), 'd']
'''

data = [(), (), ('',), ('a', 'b'), ('a', 'b', 'c'), ('d')]
filtered_data = [t for t in data if t]
print(filtered_data)