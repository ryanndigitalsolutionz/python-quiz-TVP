'''
A Python program that gets the top three items in a shop.
Sample data: 
{'item1': 45.50, 'item2':35, 'item3': 41.30, 'item4':55, 'item5': 24}

Expected Output:
item4 55
item1 45.5
item3 41.3
'''

from collections import Counter

data = {'item1': 45.50, 'item2': 35, 'item3': 41.30, 'item4': 55, 'item5': 24}
top_three = Counter(data).most_common(3)
for item, value in top_three:
    print(f"{item} {value}")

