#calculator.py
#author: Rick Patel
#Description: A calculator that performs basic arithmetic operations

#method to add 2 values
def add(x, y):
    return x + y

#method to subtract 2 values
def subtract(x, y) :
    return x - y

#method to multiply 2 values
def multiply (x, y):
    return x * y

#method to divide 2 values
def divide (x, y):
    if y == 0:
        return ("Cannot divide by 0")
    return x / y


def main():
    print("Calculator Program")
    print("You can add | subtract | multiply | divide ")

    while True:
        op = input("\nEnter operation (or 'exit' to quit): ").strip().lower()
        if op == "exit":
            print("Goodbye!")
            break

        #invalid case
        if op not in ("add", "subtract", "multiply", "divide"):
            print("Invalid operation. Try again.")
            continue

        #get input from user
        try:
            x = float(input("Enter first number: "))
            y = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input. Please enter numbers only.")
            continue

        #check which method to execute
        if op == "add":
            result = add(x, y)
        elif op == "subtract":
            result = subtract(x, y)
        elif op == "multiply":
            result = multiply(x, y)
        elif op == "divide":
            result = divide(x, y)

        print(f"Result: {result}")

        if __name__ == "__main__":
            main()






















