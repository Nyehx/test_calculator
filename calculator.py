class Calculator:
    """Простой калькулятор с базовыми операциями."""

    def add(self, a: float, b: float) -> float:
        """Сложение двух чисел."""
        return a + b

    def subtract(self, a: float, b: float) -> float:
        """Вычитание b из a."""
        return a - b

    def multiply(self, a: float, b: float) -> float:
        """Умножение двух чисел."""
        return a * b

    def divide(self, a: float, b: float) -> float:
        """Деление a на b. Бросает исключение при делении на 0."""
        if b == 0:
            raise ValueError("Деление на ноль невозможно")
        return a / b

    def power(self, a: float, b: float) -> float:
        """Возведение в степень."""
        return a ** b

    def sqrt(self, a: float) -> float:
        """Квадратный корень. Проверка на отрицательные числа."""
        if a < 0:
            raise ValueError("Невозможно извлечь корень из отрицательного числа")
        return a ** 0.5

    def buh(self, a: float) -> float:
        return a
