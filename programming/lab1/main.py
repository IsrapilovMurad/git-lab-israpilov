def calculate(a, b, op):
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        return "Ошибка: деление на ноль" if b == 0 else a / b
    return "Неизвестная операция"

if __name__ == "__main__":
    x = float(input("Введите первое число: "))
    operation = input("Операция (+, -, *, /): ")
    y = float(input("Введите второе число: "))
    print("Результат:", calculate(x, y, operation))
