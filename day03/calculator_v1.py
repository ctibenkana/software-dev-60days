# Calculator (Variables + types)
num1_text = input("Enter the first number: ").strip()
op = input("Choose an operation (+, -, *, /): ").strip()
num2_text = input("Enter the second number: ").strip()

# covert text to numbers (float handles both integers and decimals)
try:
    num1 = float(num1_text)
    num2 = float(num2_text)
except ValueError:
    print("\nError: Please enter valid numbers (e.g. 10, 3.5).")
    raise SystemExit

# Perform calculations
if op == "+":
    result = num1 + num2
elif op == "-":
    result = num1 - num2
elif op == "*":
    result = num1 * num2
elif op == "/":
    if num2 == 0:
        print("\nError: Division by Zero is not allowed.")
        raise SystemExit
    result = num1 / num2
else:
    print("\nError: Invalid operation. please use one of these: +, -, *, /")
    raise SystemExit
print(f"\nResults: {num1} {op} {num2} = {result}")
