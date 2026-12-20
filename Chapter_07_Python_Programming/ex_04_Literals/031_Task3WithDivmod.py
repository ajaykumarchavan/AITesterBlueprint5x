# Take two integer inputs from the user
num1 = int(input("Enter num1: "))
num2 = int(input("Enter num2: "))

# Calculate both at once using divmod
quotient, remainder = divmod(num1, num2)

# Print the results
print("Q ->", quotient)
print("R ->", remainder)
