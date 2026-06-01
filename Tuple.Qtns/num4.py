'''
A Python program that converts a given tuple of positive integers into an integer.
Original tuple:
(1, 2, 3)
Convert the said tuple of positive integers into an integer:
123
Original tuple:
(10, 20, 40, 5, 70)
Convert the said tuple of positive integers into an integer:
102040570
'''

data = (1, 2, 3)
result = int(''.join(map(str, data)))
print(result)

data = (10, 20, 40, 5, 70)
result = int(''.join(map(str, data)))
print(result)