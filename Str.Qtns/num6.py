'''
A brief and simple Python program that inserts space after every capital letter appears in a given word.
'''
def space_after_capital(word):
    result = ""
    for char in word:
        if char.isupper() and result:
            result += " "
        result += char
    return result

input = "PythonIsFascinating"
output = space_after_capital(input)
print(output)