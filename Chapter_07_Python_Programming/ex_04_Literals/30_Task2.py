# Task for the Today
# Take a 2 input from the user
# Print the Quotient and Remainder ( %, divmod explore)
# 15 ->  num1
# 2 -> num2
# Q -> 7
# R -> 1

# Take two integer inputs from the user
num1 = int(input("Enter num1: "))
num2 = int(input("Enter num2: "))

# Calculate Quotient and Remainder
quotient = num1 // num2
remainder = num1 % num2

# Print the results
print("Q ->", quotient)
print("R ->", remainder)
