'''
A Python program to remove duplicate characters from a given string.
'''
def omit_duplicate(s):
    seen = set()
    result = []
    for char in s:
        if char not in seen:
            seen.add(char)
            result.append(char)
    return ''.join(result)

input = "Hello World"
output = omit_duplicate(input)

print("Original: ", input)
print("Without duplicates:", output)