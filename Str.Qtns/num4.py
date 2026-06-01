'''
A Python program that deletes all occurences of a specified character in a given string.
'''
original_string = "Delete all occurrences of a specified character in a given string."

char_to_omit = "a"

modified_string = original_string.replace(char_to_omit, "")

print("Original: ", original_string)
print("Modified: ", modified_string)