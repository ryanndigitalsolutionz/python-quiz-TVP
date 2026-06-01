'''
A Python program that counts the number of leap years within the range of years. Ranges of years should be accepted as strings.
'''
def leap_years(year_range):
    start_year, end_year = map(int, year_range.split('-'))
    leap_count = 0
    
    for year in range(start_year, end_year + 1):
        if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
            leap_count += 1
            
    return leap_count

print(leap_years("1998-2002"))
print(leap_years("2003-2027"))