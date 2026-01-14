def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    return a / b if b != 0 else "Cannot divide by zero"

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Sum:", add(a, b))
print("Difference:", sub(a, b))
print("Product:", mul(a, b))
print("Division:", div(a, b))
