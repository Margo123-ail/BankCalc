# deposit.py
import validation

def calculate_deposit(amount, rate, years):
    """Расчет вклада с простыми процентами"""
    # Проверка данных
    if not validation.validate_positive_float(amount):
        raise ValueError("Сумма должна быть положительной")
    if not validation.validate_rate(rate):
        raise ValueError("Ставка должна быть >= 0")
    
    # Расчет простых процентов
    total = amount * (1 + (rate / 100) * years)
    return round(total, 2)

def calculate_profit(amount, rate, years):
    """Прибыль по вкладу"""
    total = calculate_deposit(amount, rate, years)
    return round(total - amount, 2)

# Для тестирования
if __name__ == "__main__":
    test_amount = 100000
    test_rate = 8
    test_years = 3
    result = calculate_deposit(test_amount, test_rate, test_years)
    profit = calculate_profit(test_amount, test_rate, test_years)
    print(f"Сумма: {test_amount}, Ставка: {test_rate}%, Срок: {test_years} лет")
    print(f"Итог: {result} руб.")
    print(f"Прибыль: {profit} руб.")
