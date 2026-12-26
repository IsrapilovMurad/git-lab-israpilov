def convert_number(n):
    sign = "-" if n < 0 else ""
    n = abs(n)
    return sign + bin(n)[2:], sign + oct(n)[2:], sign + hex(n)[2:].upper()

if __name__ == "__main__":
    num = int(input("Введите целое число: "))
    b, o, h = convert_number(num)
    print(f"2-ичная: {b} | 8-ричная: {o} | 16-ричная: {h}")
