name = input("Enter your name: ")
# Write your solution here
print("Hello " + name+"!")

#Write a Python program that prints a multiplication table for a given number using printf formatting.

number  = int(input("Enter a number: "))
print("Multiplication Table for", number)

for i in range(1,11):
    product=number * i
    print("%d x %d = %d" % (number, i, product))
