# Separate and print odd and even numbers from an array.

arr= [4, 1, 2, 3, 4]

even_numbers = []
odd_numbers = []

for num in arr:
    if num%2==0:
        even_numbers.append(num)
    else:
        odd_numbers.append(num)

print("Even Numbers:", *even_numbers, "Odd Numbers:", *odd_numbers)