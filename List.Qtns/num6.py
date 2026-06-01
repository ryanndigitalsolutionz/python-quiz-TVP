'''
A Python program that rounds the numbers in a given list, print the minimum and maximum numbers and multiply the numbers by 5. Print the unique numbers in ascending order separated by space.
'''

def num(lst):
    rounded_numbers = [round(num) for num in lst]
    multiplied_numbers = [num * 5 for num in rounded_numbers]
    unique_numbers = sorted(set(multiplied_numbers))
    
    print("Rounded Numbers:", rounded_numbers)
    print("Unique Numbers in Ascending Order:", ' '.join(map(str, unique_numbers)))

numbers = [22.4, 4.0, 16.22, 9.1, 11.0, 12.22, 14.2, 5.2, 17.5]
num(numbers)