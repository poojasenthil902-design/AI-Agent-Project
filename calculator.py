def add_numbers(a, b):
    return a + b

def divide_numbers(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b


print("===== SAFE AI AGENT =====")

try:
    task = input("Enter operation (add/divide): ").lower()

    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    if task == "add":
        result = add_numbers(a, b)

    elif task == "divide":
        result = divide_numbers(a, b)

    else:
        result = "Invalid operation"

    print("Agent Result:", result)

except ValueError:
    print("Error: Please enter valid numbers.")

