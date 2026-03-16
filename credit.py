# credit.py
import validation

def calculate_credit(amount, rate, years):
    """Расчет ежемесячного платежа по кредиту"""
    # Проверка данных
    if not validation.validate_positive_float(amount):
        raise ValueError("Сумма должна быть положительной")
    if not validation.validate_rate(rate):
        raise ValueError("Ставка должна быть >= 0")
    
    # Расчет
    months = years * 12
    monthly_rate = rate / 100 / 12
    
    if monthly_rate == 0:
        payment = amount / months
    else:
        payment = amount * (monthly_rate * (1 + monthly_rate) ** months) / ((1 + monthly_rate) ** months - 1)
    
    return round(payment, 2)

def calculate_total_payment(amount, rate, years):
    """Общая сумма выплат"""
    monthly = calculate_credit(amount, rate, years)
    return round(monthly * years * 12, 2)

def calculate_overpayment(amount, rate, years):
    """Переплата по кредиту"""
    total = calculate_total_payment(amount, rate, years)
    return round(total - amount, 2)
