def calculate(a, b, op):
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        if b == 0:
            return "╬°шсър: фхыхэшх эр эюы№"
        return a / b

a = float(input("Первое число: "))
b = float(input("Второе число: "))
op = input("Операция (+, -, *^): ").strip()
result = calculate(a, b, op)
print("Результат:", result)
