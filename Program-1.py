class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b


if __name__ == "__main__":
    a = float(input("Enter a: "))
    b = float(input("Enter b: "))
    op = input("Enter operation (add/sub/mul/div): ")

    calc = Calculator()

    if op == "add":
        print("Result:", calc.add(a, b))
    elif op == "sub":
        print("Result:", calc.subtract(a, b))
    elif op == "mul":
        print("Result:", calc.multiply(a, b))
    elif op == "div":
        print("Result:", calc.divide(a, b))
    else:
        print("Invalid operation")
