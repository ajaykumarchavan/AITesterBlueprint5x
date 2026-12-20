# Leap year checker program
year=int(input("Enter a year: "))

def is_leap_year(year):
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        print(year, "is a leap year.")
        return True
    else:
        print(year, "is not a leap year.")
        return False

is_leap_year(year)
