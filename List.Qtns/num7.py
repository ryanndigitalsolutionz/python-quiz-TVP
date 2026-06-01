'''
A Python program that counts the number of lists in a given list of lists.
'''
def count_lists(shelf):
    return sum(1 for item in shelf if isinstance(item, list))

list_of_lists = [[2, 4], [6, 8], [4, 5, 8], [10, 12, 14]]
number_of_lists = count_lists(list_of_lists)
print("Number of lists:", number_of_lists)