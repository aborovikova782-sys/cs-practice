def calculate(a, b, op):
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    return None

def main():
    a = float(input("Первое число: "))
    b = float(input("Второе число: "))
    op = input("Операция (+, -^): ").strip()
    result = calculate(a, b, op)
    print("Результат:", result)

if __name__ == "__main__":
    main()
