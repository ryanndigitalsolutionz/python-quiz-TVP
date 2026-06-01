'''
A Python program that moves all zero digits to the very end of a given list of numbers, without changing the order of the non-zero digits.
'''
def end_with_zeros(lst):
    non_zero_digits = [num for num in lst if num != 0]
    zero_digits = [num for num in lst if num == 0]
    return non_zero_digits + zero_digits

numbers = [8, 4, 3, 10, 2, 7, 15, 91, 0, 9, 1, 5, 0, 0, 0, 0, 0, 20, 0, 11, 40, 0, 6, 2]
result = end_with_zeros(numbers)
print(result)