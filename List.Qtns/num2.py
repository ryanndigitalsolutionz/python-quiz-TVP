'''
A Python program that calculates the difference between the two lists (a list of the first and of the last 5 elements where the values are square numbers between 1 and 30 (both included)).
'''
squares = [x**2 for x in range(1, 31)]
first_five = squares[:5]
last_five = squares[-5:]
difference = [abs(a - b) for a, b in zip(first_five, last_five)]
print(difference)