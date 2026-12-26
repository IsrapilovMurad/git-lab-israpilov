def convert_number(n):
    return bin(n)[2:], oct(n)[2:], hex(n)[2:].upper()

num = int(input("Введите целое число: "))
b, o, h = convert_number(num)
print(f"2-ичная: {b}, 8-ричная: {o}, 16-ричная: {h}")
