class Calculator:

    num1=0
    num2=0

    def __init__(self):
        print("Default Constructor Called")

    def sum(self, num1, num2):
        self.num1 = num1
        self.num2 = num2
        return self.num1 + self.num2

    def sub(self, num1, num2):
        self.num1 = num1
        self.num2 = num2    
        return self.num1 - self.num2

    def mul(self, num1, num2):
        self.num1 = num1
        self.num2 = num2
        return self.num1 * self.num2

    def div(self, num1, num2):
        self.num1 = num1
        self.num2 = num2        
        if self.num2 != 0:
            return self.num1 / self.num2
        else:
            return "Error: Division by zero is not allowed."

    def modulus(self, num1, num2):
        self.num1 = num1
        self.num2 = num2
        if self.num2 != 0:
            return self.num1 % self.num2
        else:
            return "Error: Division by zero is not allowed."

calcu=Calculator()
print(calcu.sum(10, 5))
print(calcu.sub(10, 5))
print(calcu.mul(10, 5))
print(calcu.modulus(10, 5))
print(calcu.div(10, 5))

# Accessing Attributes
print("Value of a:", calcu.num1)
print("Value of b:", calcu.num2)