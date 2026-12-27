def analyze_numbers(nums):
    if not nums:
        return "Список пуст"
    return f"Сумма: {sum(nums)} | Мин: {min(nums)} | Макс: {max(nums)} | Среднее: {sum(nums) / len(nums):.2f}"

if __name__ == "__main__":
    raw = input("Введите числа через пробел: ").split()
    numbers = [float(x) for x in raw]
    print(analyze_numbers(numbers))
