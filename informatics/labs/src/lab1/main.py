def to_binary(n):
    return bin(n)[2:]

num = int(input("Введите число: "))
print("Двоичное представление:", to_binary(num))
